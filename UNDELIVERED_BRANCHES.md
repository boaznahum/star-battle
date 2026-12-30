# Undelivered branches

Checked 2026-12-30 against `main` at `4f89c7b`. "Undelivered" = has commits that are not in `main`. All of them are pushed to GitHub. Remove a row once its branch is merged or dropped.

| Branch | Last commit | Commits not in main | What it holds | Notes |
|---|---|---|---|---|
| `claude/lucid-euler-m6d58o` | 2026-12-13 `562ca98` | 2 | Board 9 "Take the (actual) L" (11×11, 2★) = Part 5 Puzzle 4, `puzzles/p9s.py`, 6 pictures, web page rebuild | **Already live** on the web page (merged into `gh-pages`), so `main` is behind the site. Merges cleanly |
| `claude/beautiful-galileo-bf8neg` | 2026-12-08 `1d4f8dc` | 18 | Board generator (`gen_logic.py`), named levels (`levels.py`), r/starbattle rating stats (`site_stats.py`, `site_boards.json`), counting by tier in `mode2.py`/`engine_k.py`, Boards 9, 11, 13, 14, 15 | Engine changes: run the checks in `CLAUDE.md` before merging |
| `claude/sweet-heisenberg-x817lh` | 2026-12-14 `d3d35cf` | 2 | Board 9 (15×15, 3★); instructions: a "check" = a solution exists and the marks match it | |
| `claude/dreamy-einstein-nbt3d6` | 2026-11-30 `53f09fa` | 2 | Board 9 (10×10, 2★) and Board 10 (10×10, 2★) | |
| `claude/vibrant-pasteur-8ala71` | 2026-11-29 `cf46b5d` | 1 | `lab_boards.py`: runs StarBattleLab (starbattle.org) puzzles through modes a–d | Merges cleanly |
| `claude/beautiful-rubin-gw6d0r` | 2026-11-29 `224b197` | 8 | Web page publishing notes, handoff note in `status.md` | Open PR #6. Conflicts with `main`. `make_site.py` is already the same in `main`; mostly the handoff note is left, so probably drop |

**Merge problem:** four branches each have a different "Board 9" (`guide/sb/data/board9.json`). Each merges cleanly into `main` alone, but they conflict with each other. The guide uses the one in `lucid-euler`, so merge that first and renumber the others.

`gh-pages` is also ahead of `main`, but only by merge commits and the `lucid-euler` work.

## Delivered: nothing left to merge

`claude/beautiful-dijkstra-gvaobk`, `claude/least-most-wording`, `claude/sweet-ramanujan-yr9efb`

## Only in a chat, not on any branch

- **10×10, 2★ board the guide's rules can't finish** (session "Board no-guessing step", 2026-12-09). Mode d: one solution. From Boaz's position, mode c stops after 8 steps with no star placed. Not saved in `boards.md`:
  ```
  GRID = ["ABBBBBBBCC","ADDEEEBCCC","ADDDEBBFCC","ADDDEBFFFC","DDDDEBBFFC",
          "DDGDEEHHHC","DGGDEGIHHJ","DGGGGGIHHJ","DDGGIIIIJJ","IIIIIJJJJJ"]
  ```
- **StarBattleLab test** (session "Star Battle repo health checks and tasks", 2026-11-29): 38 of their 10×10 2★ expert boards, 8 level c, 30 level d. The result files are in git-ignored `guide/sb/out/data/`; `lab_boards.py` can make them again (boards 1–20 and 5701–5718 of `10-2-expert.txt`).
