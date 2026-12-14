import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/prepare_delivery.py"
spec = importlib.util.spec_from_file_location("prepare_delivery", SCRIPT)
assert spec is not None and spec.loader is not None
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PrepareDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="history-guess-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        spoiler_folder = self.root / "archive/run_002_spoiler_event"
        spoiler_folder.mkdir(parents=True)
        self.sources = {
            "clue": spoiler_folder / "spoiler_event_clue.png",
            "reveal": spoiler_folder / "spoiler_event_reveal.webp",
        }
        # Fixture bytes are deliberately opaque: this helper copies images,
        # it neither decodes them nor fabricates rendered media.
        self.sources["clue"].write_bytes(b"clue-fixture-bytes")
        self.sources["reveal"].write_bytes(b"reveal-fixture-bytes")
        self.state = {
            "used_ids": ["another_event", "spoiler_event"],
            "run_number": 2,
            "current_event": {
                "id": "spoiler_event", "answer": "Hidden answer",
                "hint": "Unchanged hint",
                **{role + "_image": str(path) for role, path in self.sources.items()},
            },
        }
        self.state_path = self.root / "state.json"
        self.state_path.write_text(json.dumps(self.state))

    def test_neutral_names_parents_and_byte_identical_copies(self):
        targets = module.prepare_delivery(self.state_path)
        state = json.loads(self.state_path.read_text())
        token = state["current_event"]["delivery_id"]
        self.assertRegex(token, r"^[0-9a-f]{32}$")
        for role, target in targets.items():
            path = Path(target)
            self.assertNotIn("spoiler_event", target)
            self.assertEqual(path.parent, self.root / "delivery" / token)
            self.assertEqual(path.name, f"puzzle_{token}_{role}{self.sources[role].suffix}")
            self.assertEqual(path.read_bytes(), self.sources[role].read_bytes())
            self.assertEqual(state["current_event"][f"archive_{role}_image"], str(self.sources[role]))
        self.assertEqual(state["used_ids"], self.state["used_ids"])
        self.assertEqual(state["run_number"], self.state["run_number"])
        self.assertEqual(state["current_event"]["answer"], self.state["current_event"]["answer"])

    def test_idempotent_for_same_prepared_pair(self):
        first = module.prepare_delivery(self.state_path)
        before = self.state_path.read_bytes()
        second = module.prepare_delivery(self.state_path)
        self.assertEqual(first, second)
        self.assertEqual(before, self.state_path.read_bytes())

    def test_missing_image_does_not_change_state_or_copy_partial_pair(self):
        self.sources["reveal"].unlink()
        before = self.state_path.read_bytes()
        with self.assertRaises(ValueError):
            module.prepare_delivery(self.state_path)
        self.assertEqual(before, self.state_path.read_bytes())
        self.assertFalse((self.root / "delivery").exists())

    def test_new_generation_gets_new_id_even_if_cycle_and_event_repeat(self):
        first = module.prepare_delivery(self.state_path)
        self.state_path.write_text(json.dumps(self.state))
        second = module.prepare_delivery(self.state_path)
        self.assertNotEqual(first, second)
        for role in first:
            self.assertTrue(Path(first[role]).is_file())
            self.assertTrue(Path(second[role]).is_file())

    def test_stale_delivery_id_does_not_skip_a_new_source_pair(self):
        first = module.prepare_delivery(self.state_path)
        state = json.loads(self.state_path.read_text())
        for role, source in self.sources.items():
            state["current_event"][role + "_image"] = str(source)
        self.state_path.write_text(json.dumps(state))
        second = module.prepare_delivery(self.state_path)
        self.assertNotEqual(first, second)

    def test_cli_prints_only_spoiler_free_clue_and_exact_caption(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--state", str(self.state_path)],
            check=True, capture_output=True, text=True,
        )
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("MEDIA:/"))
        self.assertNotIn("spoiler_event", lines[0])
        self.assertEqual(lines[1], "Good morning! What do you see?")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
