#!/usr/bin/env python3
"""Stage spoiler-free delivery copies without changing the puzzle or archive.

The event slug may occur in both a provider's filename and an archive folder.
Never deliver those paths directly. This script updates only runtime state,
keeps original image paths for archiving, and prints the exact clue response.
No image generation, scheduling, network requests, or delivery is performed.
"""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import uuid

IMAGE_EXTENSIONS = {".webp", ".png", ".jpg", ".jpeg", ".gif"}
ROLES = ("clue", "reveal")
TOKEN_PATTERN = re.compile(r"[0-9a-f]{32}")


def prepare_delivery(state_path, delivery_dir=None):
    state_path = Path(state_path).expanduser().resolve()
    root = (
        Path(delivery_dir).expanduser().resolve()
        if delivery_dir is not None
        else state_path.parent / "delivery"
    )
    original = state_path.read_bytes()
    state = json.loads(original)
    event = state["current_event"]
    sources = {}
    for role in ROLES:
        source = Path(event[f"{role}_image"]).expanduser().resolve()
        if source.suffix.lower() not in IMAGE_EXTENSIONS:
            raise ValueError(f"Unsupported {role} image extension")
        if not source.is_file() or source.stat().st_size == 0:
            raise ValueError(f"Missing or empty {role} image")
        sources[role] = source

    # An unchanged already-prepared puzzle keeps its ID and delivery paths.
    existing_id = event.get("delivery_id", "")
    if isinstance(existing_id, str) and TOKEN_PATTERN.fullmatch(existing_id):
        expected_dir = root / existing_id
        if all(
            source.parent == expected_dir
            and source.name == f"puzzle_{existing_id}_{role}{source.suffix.lower()}"
            for role, source in sources.items()
        ):
            return {role: str(source) for role, source in sources.items()}

    # Directory creation is exclusive, so reruns cannot overwrite an older pair.
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    while True:
        token = uuid.uuid4().hex
        target_dir = root / token
        try:
            target_dir.mkdir(mode=0o700)
            break
        except FileExistsError:
            continue

    targets = {}
    temp_name = None
    committed = False
    try:
        for role, source in sources.items():
            target = target_dir / f"puzzle_{token}_{role}{source.suffix.lower()}"
            shutil.copyfile(source, target)
            target.chmod(0o600)
            if target.read_bytes() != source.read_bytes():
                raise OSError(f"Delivery copy verification failed for {role}")
            targets[role] = str(target)
            # Preserve the actual source used for this pair, not a stale field
            # from a previous event or another generation of the same event.
            event[f"archive_{role}_image"] = str(source)
            event[f"{role}_image"] = str(target)
        event["delivery_id"] = token

        # Do not replace a state file changed by another run while staging.
        if state_path.read_bytes() != original:
            raise RuntimeError("Puzzle state changed during delivery preparation")
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", prefix=".delivery-state-",
            dir=state_path.parent, delete=False
        ) as temporary:
            temp_name = temporary.name
            json.dump(state, temporary, ensure_ascii=False, indent=2)
            temporary.write("\n")
            temporary.flush()
            os.fsync(temporary.fileno())
        os.chmod(temp_name, 0o600)
        os.replace(temp_name, state_path)
        committed = True
    finally:
        if temp_name is not None and os.path.exists(temp_name):
            os.unlink(temp_name)
        if not committed:
            shutil.rmtree(target_dir)
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--state", type=Path,
        default=Path.home() / ".hermes/history-guess/state.json"
    )
    parser.add_argument("--delivery-dir", type=Path)
    args = parser.parse_args()
    paths = prepare_delivery(args.state, args.delivery_dir)
    print(f"MEDIA:{paths['clue']}")
    print("Good morning! What do you see?")


if __name__ == "__main__":
    main()
