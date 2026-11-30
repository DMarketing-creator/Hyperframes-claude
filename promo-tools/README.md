# Promo pipeline (six 9:16 videos)

`make_specs.py` writes one JSON spec per video into `specs/`; `build.py` turns a spec into a HyperFrames project
(TTS voice-over, word-timed captions + `.srt`, ducked instrumental bed, scene plates / screens / stills, end card)
and optionally renders it; `run_all.sh` does all six.

| spec | project dir | output |
|---|---|---|
| mclink-ph-brand | `mclink-ph-brand-9x16` | McLink_PH_Brand_9x16_66s.mp4 |
| mclink-ph-followme | `mclink-ph-followme-9x16` | McLink_PH_FollowMe_9x16_66s.mp4 |
| mps-solutions | `mps-solutions-promo-9x16` | MPS_Solutions_Promo_9x16_74s.mp4 |
| smile-ai-recruiter | `smile-ai-recruiter-75s-9x16` | SMILE_AI_Recruiter_9x16_75s.mp4 |
| mclink-asia-rental | `mclink-asia-rental-9x16` | McLink_Asia_Rental_9x16_68s.mp4 |
| mclink-asia-solutions | `mclink-asia-solutions-9x16` | McLink_Asia_Solutions_9x16_72s.mp4 |

## Replacing placeholders with real footage
Each project's `FOOTAGE_NEEDED.md` lists the missing clips. Drop MP4s into `<project>/assets/footage/` using the
listed names (`s03.mp4`, or `s05a.mp4` / `s05b.mp4` for multi-shot scenes), then:

    python3 promo-tools/build.py promo-tools/specs/<spec>.json --render

Clips are muted and cover-fitted to 1080x1920; the voice-over, captions and end card are unchanged.
Set `"placeholder_tag": false` in a spec to hide the "PLACEHOLDER FOOTAGE" label.
