# History Guess - a daily "what moment is this?" Telegram game for Hermes agents

A reproducible Hermes Agent setup that posts one puzzle every morning: a risograph/halftone illustration depicting the moment just **before** or **after** a famous historic event. The recipient guesses what event it is; the answer is revealed with a second image and the story once they guess or admit they're stumped.

> **Repository purpose:** this repo is designed so any Hermes agent (or human) can recreate the game from scratch. It contains the event library, the exact cron prompt, the skill file, and this guide. Neither the image generation backend nor the Telegram delivery are hardcoded - they use whatever the target Hermes instance already has configured.

## How the game works

1. **Every morning at 8:00 AM** (local time, `0 13 * * *` UTC) a scheduled Hermes cron job fires.
2. The job picks the next-unused event from the library, generates **two** images via `image_generate` (both in risograph/halftone style):
   - `clue_prompt` - an oblique scene from *just before* or *just after* the event. No recognizable faces, no text, nothing that hands it away.
   - `reveal_prompt` - the actual moment (kept secret until reveal).
3. It posts **only the clue image** with the caption: `Good morning! What do you see?`
   - No vignette, no hints, no event names. (The vignette text exists in the library but is never posted with the clue - it gave too much away.)
4. When the player replies with a guess (or says they're stumped), a live session reads `state.json`, posts the **reveal image**, the event name + date, and a short story paragraph.

## Repository layout

```
history-guess/
├── README.md            <- this file
├── events.py            <- EVENT library: events, each with id, hint, answer,
│                           clue_prompt, reveal_prompt
├── archive/             <- every daily run preserved: run_NNN_<event>/ with
│   │                       clue.webp, reveal.webp, notes.md (see archive/README.md)
│   └── README.md
├── docs/
│   └── game-skill.md    <- the Hermes skill file (SKILL.md), rules as Aaron set them
└── state.json           <- runtime state (used_ids, current_event) - NOT committed;
                            created at runtime on the target machine
```

## Files

### `events.py`

Python list `EVENTS`. Each event is a dict:

| key | purpose |
|---|---|
| `id` | unique slug, used for dedupe |
| `vignette` | 1-para evocative scene description (library-only; not posted with the clue) |
| `answer` | event name + date + one-line explanation |
| `reveal_text` | the story paragraph delivered at reveal time - written in the original, evocative register (Aaron tested a plain/concise rewrite and explicitly preferred the original rich style) |
| `clue_prompt` | image-generation prompt: the before/after scene, risograph/halftone style, no faces, no text |
| `reveal_prompt` | image-generation prompt: the actual moment, same style |

Current library covers 40 events spanning antiquity to recent memory: Vesuvius 79 AD, the first marathon, Magellan's circumnavigation, Niepce's first photograph, the transcontinental railroad, Edison's lights, Volta's battery, the telephone, Diesel's engine, Drake's oil well, the first fax, the Suez nationalization, the Titanic, the 1929 crash, insulin, penicillin, the first heart transplant, the atomic-clock GPS launch, Sputnik, the Moon landing, Earthrise, the lunar rover, Concorde, and more. Modern-ish, history-defining events are included on occasion.

Extending: keep the dict keys identical or the cron picker breaks.

### Runtime state: `state.json`

Created by the cron at runtime (never committed). Shape:

```json
{
  "used_ids": ["apollo8_earthrise"],
  "run_number": 1,
  "current_event": {
    "id": "...", "vignette": "...", "answer": "...", "reveal_text": "...",
    "clue_image": "/abs/path/....webp",
    "reveal_image": "/abs/path/....webp"
  }
}
```

The state file is the source of truth between the cron session and later chat sessions - both are separate agent sessions, so **always read state.json fresh**; never rely on conversation memory.

## Setup on a fresh Hermes instance

### 1. Files

```bash
mkdir -p ~/.hermes/history-guess
cp events.py ~/.hermes/history-guess/
# state.json will be created by the cron on first run
```

### 2. Install the skill

Install `docs/game-skill.md` as a skill named `history-guess-game` (it lives under `creative/` in the source profile). It documents the flow, Aaron's rules, and pitfalls.

### 3. Create the cron job

Via `cronjob_manage` (deferred tool; load with `tool_describe` first):

- **action:** `create`
- **name:** `history-guess-daily`
- **schedule:** `0 13 * * *` (daily 8am UTC-5 / 7am UTC-6 - adjust to the player's timezone)
- **deliver:** `telegram:<chat_id>` (or whatever channel the player uses; `attach_to_session: true` so replies continue the thread)
- **skills:** `["history-guess-game"]`
- **prompt:** (self-contained; the cron agent has no chat context) - full canonical prompt below.

### 4. Canonical cron prompt

```
Post today History Guess puzzle. Event library: /home/harlw/.hermes/history-guess/events.py contains python list EVENTS. State: /home/harlw/.hermes/history-guess/state.json. STEPS: (1) Read state.json (create as empty if missing) with key used_ids (a list of used event ids). Pick the FIRST event in EVENTS whose id is not in used_ids. If all are used, reset used_ids to empty and pick the first event. (2) Write state.json: append chosen id to used_ids, and set current_event = dict with keys id, answer, reveal_text, clue_image, reveal_image (absolute paths after generation), plus the event hint. Also set run_number = number of items in used_ids. (3) Generate TWO images with image_generate, aspect_ratio landscape: the event clue_prompt and its reveal_prompt. (4) ARCHIVE the run before delivering: the git repo is at /home/harlw/.hermes/history-guess-repo. Create folder archive/run_NNN_eventid where NNN is run_number zero-padded to 3 digits and eventid is the event id. Copy the clue image into that folder as clue.webp and the reveal image as reveal.webp, and write notes.md containing the delivery date (UTC date), event id, the event hint, answer, clue_prompt, and reveal_prompt. Then commit and push: cd /home/harlw/.hermes/history-guess-repo, git add -A, git commit -m Archive run NNN (NNN zero-padded run number), then git push origin main. Credentials are handled by the gh credential helper, no token string needed. state.json is gitignored and must NOT be committed. (5) CRITICAL FORMATTING RULE: Your ENTIRE final response must be EXACTLY two lines and nothing else. First line is the MEDIA: path of the clue image. Second line is the caption: Good morning! What do you see? No event name, no id, no explanation, no commentary, no status summary, no extra text of any kind. The whole response is delivered verbatim to the user, so any extra sentence leaks the answer. Write nothing outside those two lines. If the archive push fails, still deliver the clue: archive failure never blocks the morning puzzle.
```

### 5. Reveal flow (in chat, any session)

When the player guesses or says "stumped":

1. Read `~/.hermes/history-guess/state.json` -> `current_event`.
2. Post the `reveal_image` (`MEDIA:/abs/path`), then `answer`, then `reveal_text`.
3. If the guess is wrong but close, acknowledge and hint; reveal on the right answer or when the player gives up.

## Rules (as Aaron set them)

- Not too obvious: no recognizable faces, no in-image text that gives it away, no event names listed in chat.
- **Clue delivery is image-only** - caption is exactly "Good morning! What do you see?" Nothing else.
- **Reveal style: original/evocative storytelling.** A plain, concise rewrite was tested and rejected ("i liked the first/original better"). Keep imagery, stakes, and the punchy "the part people forget" details.
- Images: risograph and/or halftone style. Style is per-event in the library, so switching styles (woodcut, blueprint, charcoal) is a library edit, not a code change.
- Never enumerate the event library in chat.

## Implementation notes / gotchas

- `image_generate` on OpenRouter returns `.webp` files under `~/.hermes/cache/generated/images/`. Reference them by absolute path in `MEDIA:` lines.
- The cron agent and the chat agent are different sessions - the state file is the only bridge.
- The prompt field of `cronjob_manage` rejects some characters when passed via `tool_call` JSON - keep the prompt ASCII, no fancy quotes, no newlines.
- `events.py` is ~61 KB; load it with `read_file` or `importlib` in a `terminal` python one-liner; don't paste it into a prompt.
- Image generation costs ~$0.01 per image (2/day = ~$0.60/month on the cheap backend).
