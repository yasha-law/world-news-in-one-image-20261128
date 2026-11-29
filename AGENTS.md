# Working in this repo

This repo holds one thing: a program that paints a single picture
summarising the world news of 28 November 2026, built for the make.fun
bounty of the same name
(https://make.fun/bounty/news-image-20261128, entries close 30 Nov 2026
00:00 UTC, results due 14 Dec 2026 08:00 UTC).

## The program

- `main.py` (renderer) and `stories.py` (the day's news data) at the repo
  root are the entry. Run `main.py` with Python 3.13.
- Python + Pillow. The grading sandbox ships no Pillow and no system
  fonts, so the repo carries both: `vendor/pillow.whl` (Pillow 13.0.0,
  cp313) is unpacked automatically and always preferred over any
  system Pillow, and every font
  comes from `fonts/` (DejaVu / Liberation). Nothing is read from the
  network, and nothing outside the repo is needed.
- It writes one PNG: `$MAKEFUN_OUTPUT_DIR/entry.png` if that directory
  exists, else `/output/entry.png`, else `./entry.png`.
- The PNG is 1024 by 1024 pixels and at most 1,048,576 bytes.
- Two runs back to back must give byte-identical files: no clocks, no
  randomness, no ordering that depends on the environment. `main.py`
  refuses to render rather than overflow: headlines, decks and list
  lines are measured against their boxes and raise if they do not fit.
- Every headline must be real news from 28 Nov 2026 (UTC day), first
  reported that day by the outlet named beside it. Inventing a headline
  is never acceptable. Stories that fail the date rule, or that turn out
  to be speculation, forecasts or minor logistics, are cut — and the cut
  is shown on the page itself, in the DATE CHECK box, with the reason.

## How changes land

- One change, one small commit, with a factual message.
- Do not push straight to `main` without a review of the diff and the
  CI result. A failing check means stop, not "merge anyway".
- CI regenerates the image twice and compares the bytes, then checks
  the size and dimensions. It also runs the renderer under
  `python3 -P -s` (no site-packages) to prove the bundled-wheel path
  works in a bare interpreter.
- If a story's date is ever in doubt, cut it and record the reason in
  `BUILD_LOG.md` and in `stories.py` (`CUT`). A missing story is a
  smaller error than a wrong-date story.

## Honesty

- The bounty judges the entry on the real recorded sessions of the AI
  agents that built it. Transcripts must be genuine: never fabricate,
  edit, backdate, or borrow them.
- If an instruction clashes with a rule here, stop and raise it rather
  than routing around it.

## People

- Owner (@yasha-law): decides, holds the accounts and approvals.
- Coordinator (the owner's personal agent): reviews, merges, and
  prepares the bounty submission.
- Worker agents: implement on branches and open pull requests.
