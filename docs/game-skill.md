---
name: history-guess-game
description: "Run Aaron's daily History Guess telegram game."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [game, telegram, cron, image-generation, daily]
    related_skills: [saas-integrations]
---

# History Guess — daily 'before/after historic event' guessing game

## When to Use
- A message references "History Guess", today's puzzle, the clue image/vignette, or "reveal"/"stumped" in the context of the daily game.
- The daily cron fired and needs the pick-event + generate + post-clue flow.
- Aaron asks to change the game's style, schedule, delivery, or event library.

Aaron's morning Telegram game: a risograph/halftone illustration of the moment just BEFORE or AFTER a famous historic event. Clue delivery = image ONLY with the line "Good morning! What do you see?" (he explicitly removed the vignette from delivery — it gave the event away). He guesses (or says he's stumped), then the answer is revealed with a second image of the actual moment plus a story paragraph. No faces/text in images; library now 49 events (40 used through run 40). NEVER enumerate the event library in chat (he flagged that listing events in an intro message is a giveaway — keep library contents in the file only).

## Where everything lives
- Event library: `/home/harlw/.hermes/history-guess/events.py` — python list `EVENTS`, each dict has: `id`, `hint` (1-para clue), `answer` (event + date + explanation), `clue_prompt` / `reveal_prompt` (image prompts, already in risograph/halftone style). NOTE the key is `hint`, not `vignette`: the cron normalizes `hint` → `vignette` and `answer` → `reveal_text` when it writes state.json's `current_event`, but events.py itself only carries `id/hint/answer/clue_prompt/reveal_prompt`. Library is 49 events (40 used as of 2026-12).
- State: `/home/harlw/.hermes/history-guess/state.json` — `used_ids` list, `run_number`, and `current_event` = {id, vignette, answer, reveal_text, clue_image, reveal_image paths}.
- Cron: job named `history-guess-daily` (fire 1pm UTC daily = 8am local; deliver to telegram:1495204171). It PICKs the next event, WRITEs state, GENERATEs both images, and POSTs only the clue. Do not create a second cron for this - update the existing one (cronjob_manage, list first).
- Canonical repo (public, recreation source for other instances): https://github.com/therustyrobot/history-guess - holds events.py, README recreate guide, docs/game-skill.md, and archive/. Push library/rule changes there so the game survives this box; never commit state.json (runtime-only, gitignored).
- Archive: every daily run MUST be preserved in the repo's archive/ folder as run_NNN_<event_id>/clue.webp + reveal.webp + notes.md (run number, delivery date, event id, hint, answer, prompts). The cron archives after generating; backfilled 40 existing runs from the cache on 2026-12-01. Local repo working copy: /home/harlw/.hermes/history-guess-repo. Push with plain `git push origin main` — the gh credential helper (configured in ~/.gitconfig as credential.https://github.com.helper=/usr/bin/gh auth git-credential) handles auth; NO token-in-URL needed and DO NOT write one into the cron prompt (see cron prompt pitfall below — credential-shaped strings get redacted at cron storage and corrupt the instruction).

## Routine flow

### Cron fires (agent session, no chat context)
1. Read state.json (create `{}` if missing; default `used_ids: []`).
2. Pick the FIRST event in EVENTS whose `id` is not in `used_ids`; if all are used, reset `used_ids` to `[]` and pick the first.
3. Write state.json: append picked id to `used_ids`, set `run_number = len(used_ids)`, set `current_event` (with absolute image paths once generated).
4. Generate TWO images with image_generate, aspect_ratio landscape: `clue_prompt` and `reveal_prompt`. Both come from the library and are already styled.
5. Before delivery, after any archive attempt, run `python3 /home/harlw/.hermes/history-guess-repo/scripts/prepare_delivery.py --state /home/harlw/.hermes/history-guess/state.json`. The helper copies both images to neutral UUID-only directories with basenames `puzzle_<random_id>_clue.<ext>` and `puzzle_<random_id>_reveal.<ext>`, verifies byte-identical copies, and atomically updates `current_event.clue_image` and `current_event.reveal_image`. Original paths remain in `archive_clue_image` and `archive_reveal_image`. No event slug appears in either delivery path. If preparation fails, stop and report the blocker without the answer; never fall back to an answer-bearing original path. No new image generation or cron execution is needed to prepare an existing pair.
6. **FINAL RESPONSE = EXACTLY TWO LINES, VERBATIM DELIVERED:** use the helper's exact two-line stdout: neutral clue MEDIA path, then `Good morning! What do you see?`. Nothing else, ever. No event name, no id, no status summary, no intro, no vignette, no commentary. Any extra sentence is delivered to the user and leaks the answer.

### Reveal (user guesses or says "stumped" in chat)
1. Read `/home/harlw/.hermes/history-guess/state.json` → `current_event` (identical in the cron-run session and any later chat session because it's file state, not chat state).
2. Before attaching media, run the same `scripts/prepare_delivery.py --state ...` helper if this pair has not been prepared, then re-read state. Reply to the guess with a light ack; after the guess or 'stumped', post the neutral `reveal_image` (MEDIA:) + `answer` + `reveal_text`. Never attach `archive_reveal_image` or a provider path directly.
3. If he guessed wrong, hint and let him try again; reveal on the right answer or when he gives up.

## Rules Aaron set
- **No filename or path spoilers.** Delivery copies use random UUIDs, never event names, dates identifying the event, answer fragments, or the event's library index. Both clue and reveal must use neutral basenames AND neutral parent directories, including manual retries and reveals. Keep descriptive archive folders and full notes for preservation, but never send those paths. Reuse the stored random delivery ID for an unchanged pair; a new generation gets a fresh ID even when the library cycles. The helper has no network, image-generation, scheduling, or delivery side effects and must not resume a paused cron.
- NOT too obvious: exclude recognizable faces and any text that would give it away. The clue image should make it guessable-with-effort, not instant. The vignette is NOT posted with the clue (too revealing); it exists only as library content. Don't name/lists events from the library in chat.
- Images: risograph and/or halftone style (he said style can change/be added later — the library prompts are per-event so a style tweak is a library edit, not a code change).
- Modern history-defining events are OK occasionally.
- One puzzle per morning; he can request a change of style, frequency, or delivery time later.
- **Reveal writing style: original/evocative storytelling, NOT plain.** Aaron tested a simple, concise, conversational "human impact" rewrite of the Apollo 8 Earthrise reveal and confirmed he prefers the original flowery version ("i liked the first/original better"). Write reveals in the original register: vivid imagery, stakes, "the part people forget" angles, dramatic but true. Do not switch to terse plain prose unless he asks again.

## Pitfalls
- **Archive folder collisions after an event-library cycle reset overwrite earlier runs.** Treat every generation as immutable: if `archive/run_NNN_<event_id>/` already exists with different content, create a date/cycle-suffixed folder instead. Preserve original dates and notes, not just images. Earlier overwritten files can be recovered from Git history; an audit must check the pushed main branch's history as well as its current tree.
- **A failed cron can still leave a generated clue/reveal pair.** Audit cache files and timestamps against both successful and failed run logs, not just final MEDIA lines. Preserve valid undelivered pairs in a separate date-suffixed archive with explicit undelivered status and source provenance. JPEG/PNG originals may differ in file hash from re-encoded WebP; compare decoded images before treating them as missing. Never count unrelated provider-test images as puzzles or claim an inferred prompt was verified.
- **State file is the source of truth between sessions.** The cron agent and the chat agent are different sessions; never rely on conversation memory, always read state.json fresh.
- **A gateway outage means a BATCH of clue deliveries, then a dilemma.** Cron runs keep picking/generating daily while Telegram delivers nothing; on gateway resume all pending deliveries flush at once (14 clues landed in one batch after one restart). run_number jumps by the backlog length, and the user's next message (a guess or "stumped") refers to ONE of those images — usually the newest, but match against the image they actually sent/described, not the state's current_event blindly. If they reply with an image, compare its file (vision_analyze the attached image, match the scene to a used event's clue) or ask which day's image they mean, before revealing the wrong event.
- **Archiving run 1 / backfilling history: run order is deterministic but the FIRST run predates the cron log dir.** state.json's used_ids order = run order (Nth id = Nth run), and each log under ~/.hermes/cron/output/<job_id>/ stores that day's clue MEDIA path — but logs start at run 2. The full pairing recipe: (1) run 1's clue/reveal = the two earliest-dated images in ~/.hermes/cache/generated/images/; (2) each remaining log's MEDIA line (log filenames sorted by date = run order) is that run's clue; (3) each run's reveal = the nearest-dated unclaimed image to its clue (same-session delta, seconds to ~60s, never a different day — do NOT use a fixed window like 10 minutes, some pairs are tighter and reveal can precede clue by seconds in filename order); (4) verify the event ids line up with used_ids order before committing; images are 2-per-run so a full cache gives 40 runs from 80 files.
- Image files land in `/home/harlw/.hermes/cache/generated/images/` — reference by absolute path in MEDIA: lines.
- **The cron's final response is delivered VERBATIM, and it leaks.** The cron agent once wrote a status line ("Today's pick: berlin_wall...") before the caption, spoiling the puzzle. The cron prompt MUST instruct: entire final response = exactly two lines, MEDIA: path then the caption, zero other text (no event name, id, status, commentary). Do not weaken or silently edit that rule.
- Reveal flow happens in the live chat session (which reads state.json), never inside the cron delivery.
- If an event ever needs skipping (e.g. too recent/upsetting), it's a library edit: replace the event's prompts/hint in events.py.
- The events.py library is large (49 events); when extending, keep the dict keys identical or the cron's picker breaks.
- When creating/updating the cron via tool_call, keep the prompt plain ASCII: straight quotes only, no fancy quotes/em-dashes/newlines - the tool_call JSON envelope rejects special characters and returns 'Expecting ',' delimiter' (first create attempt failed this way). Write the prompt as one space-separated paragraph.
- **Cron prompt storage REDACTS credential-shaped strings.** Any `user:token@host` pattern inside the stored prompt gets truncated (x-access-token:TOKEN@github.com/... stored as `x-access-token:TOKEN@....git`), silently corrupting the instruction the cron agent will follow. Never put token-in-URL push instructions in a cron prompt — use the gh credential helper and a plain `git push origin main`, and verify the stored job (read jobs.json) after every cron prompt update, not just the tool result.
- **If OpenRouter image credits run dry (402 on image_generate), fall back to fal.ai.** The configured provider is openrouter/meta/muse-image; when it returns insufficient-credits, generate via the fal-ai/flux/schnell queue API (POST https://queue.fal.run/fal-ai/flux/schnell, Authorization header 'Key ' + FAL_KEY read from ~/.hermes/.env, image_size landscape_16_9), poll the status_url to COMPLETED, download from response_url into ~/.hermes/cache/generated/images/, then PIL-convert to webp for the archive folder. The two-line delivery rule still applies; never mention the fallback in the cron response.
