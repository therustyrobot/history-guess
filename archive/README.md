# Daily Game Archive

Every run of the daily History Guess game, preserved. Each `run_NNN_<event_id>/` folder holds:

- `clue.webp` — the morning clue image (risograph/halftone scene, no text/faces)
- `reveal.webp` — the reveal image (the actual historic moment)
- `notes.md` — delivery date, event id, the vignette/clue text, the answer, and the image prompts

Run numbering follows `state.json`'s `used_ids` order (run 1 = the first ever puzzle). Historical runs backfilled from the local cache on 2026-12-01; future runs are archived automatically by the daily cron job before delivery.

`state.json` itself stays out of the repo (runtime-only, gitignored).
