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

Aaron's morning Telegram game: a risograph/halftone illustration of the moment just BEFORE or AFTER a famous historic event. Clue delivery = image ONLY with the line "Good morning! What do you see?" (he explicitly removed the vignette from delivery — it gave the event away). He guesses (or says he's stumped), then the answer is revealed with a second image of the actual moment plus a story paragraph. No faces/text in images; ~40-event library. NEVER enumerate the event library in chat (he flagged that listing events in an intro message is a giveaway — keep library contents in the file only).

## Where everything lives
- Event library: `/home/harlw/.hermes/history-guess/events.py` — python list `EVENTS`, each dict has: `id`, `vignette` (1-para clue), `answer` (event + date + explanation), `reveal_text` (fuller story), `clue_prompt` / `reveal_prompt` (image prompts, already in risograph/halftone style).
- State: `/home/harlw/.hermes/history-guess/state.json` — `used_ids` list, `run_number`, and `current_event` = {id, vignette, answer, reveal_text, clue_image, reveal_image paths}.
- Cron: job named `history-guess-daily` (fire 1pm UTC daily = 8am local; deliver to telegram:1495204171). It PICKs the next event, WRITEs state, GENERATEs both images, and POSTs only the clue. Do not create a second cron for this — update the existing one (cronjob_manage, list first).

## Routine flow

### Cron fires (agent session, no chat context)
1. Read state.json (create `{}` if missing; default `used_ids: []`).
2. Pick the FIRST event in EVENTS whose `id` is not in `used_ids`; if all are used, reset `used_ids` to `[]` and pick the first.
3. Write state.json: append picked id to `used_ids`, set `run_number = len(used_ids)`, set `current_event` (with absolute image paths once generated).
4. Generate TWO images with image_generate, aspect_ratio landscape: `clue_prompt` and `reveal_prompt`. Both come from the library and are already styled.
5. Post ONLY the clue image (MEDIA: path) + the exact minimal line "Good morning! What do you see?" — NO vignette, NO event names, NO hints beyond the image itself. Aaron was explicit: the vignette paragraph gave too much away and must not be posted with the clue. (The vignette still lives in state.json and can be used at reveal time if he wants it, but it never ships with the clue.)

### Reveal (user guesses or says "stumped" in chat)
1. Read `/home/harlw/.hermes/history-guess/state.json` → `current_event` (identical in the cron-run session and any later chat session because it's file state, not chat state).
2. Reply to the guess with a light ack; after the guess or 'stumped', post the `reveal_image` (MEDIA:) + `answer` + `reveal_text`.
3. If he guessed wrong, hint and let him try again; reveal on the right answer or when he gives up.

## Rules Aaron set
- NOT too obvious: exclude recognizable faces and any text that would give it away. The clue image should make it guessable-with-effort, not instant. The vignette is NOT posted with the clue (too revealing); it exists only as library content. Don't name/lists events from the library in chat.
- Images: risograph and/or halftone style (he said style can change/be added later — the library prompts are per-event so a style tweak is a library edit, not a code change).
- Modern history-defining events are OK occasionally.
- One puzzle per morning; he can request a change of style, frequency, or delivery time later.
- **Reveal writing style: original/evocative storytelling, NOT plain.** Aaron tested a simple, concise, conversational "human impact" rewrite of the Apollo 8 Earthrise reveal and confirmed he prefers the original flowery version ("i liked the first/original better"). Write reveals in the original register: vivid imagery, stakes, "the part people forget" angles, dramatic but true. Do not switch to terse plain prose unless he asks again.

## Pitfalls
- **State file is the source of truth between sessions.** The cron agent and the chat agent are different sessions; never rely on conversation memory, always read state.json fresh.
- Image files land in `/home/harlw/.hermes/cache/generated/images/` — reference by absolute path in MEDIA: lines.
- If an event ever needs skipping (e.g. too recent/upsetting), it's a library edit: replace prompts/vignette in events.py.
- The events.py library is large (40 events); when extending, keep the dict keys identical or the cron's picker breaks.

## Archive step (added 2026-12-01)

Every daily run MUST be preserved in the repo's archive/ folder as run_NNN_<event_id>/clue.webp + reveal.webp + notes.md (run number, delivery date, event id, hint, answer, prompts). The cron archives after generating. Push with plain `git push origin main` - the gh credential helper handles auth on this box. Local repo working copy: /home/harlw/.hermes/history-guess-repo. state.json is gitignored, never commit it. Archive failure never blocks the morning puzzle delivery.
