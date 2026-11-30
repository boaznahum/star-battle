# Star Battle

Boaz's Star Battle work, in two parts:

- **`guide/`** — the book *Star Battle: The No-Guessing Guide* (k★, built from the Meowdoku guide): its working docs, the solver and rule engine used to check every claim, the figure and puzzle scripts, the boards, pictures and data. This is what the Claude sessions work on today.
- **`app/`** — the future Python Star Battle application (Boaz's own solver). Empty for now; see `app/README.md`.

## Starting a guide session

1. Read `guide/docs/project_instructions.md` (how Boaz wants the work done), then `guide/docs/status.md` (where things stand, writing rules, links and ids, open items), `guide/docs/toolkit.md` (tools and workflows A–D) and `guide/docs/boards.md` (saved boards). `guide/docs/bootstrap_prompt.md` is the full spec.
2. `cd guide/sb` and run the quick check:
   `python3 -c "import _sb; from engine_k import *; import random; b=generate(8,2,random.Random(1)); print(b.g, solve_log(b)[0])"` → a grid and `True`.
3. Nothing to rebuild or download: every script, picture (`pics/` + `blobmap.json`) and data file (`data/`) is in the repo.

The guide itself is a Claude Doc (link and ids in `status.md`), edited in place with the Docs tools; `guide/text/` keeps exported versions.

## Rules for the code in `guide/sb`

- Run scripts from `guide/sb`. Each starts with `import _sb` (path setup: `_sb.SB`, `_sb.DATA`, `_sb.OUT`). Never hard-code `/home/claude/...`.
- Everything a script generates goes to `guide/sb/out/` (ignored by git): pictures, temporary panels, and data files via `_sb.data_out(name)` (→ `out/data/`). Only `--save` writes data into `guide/sb/data/`; commit it when you do. Never write to `/tmp` or the current folder. A picture that goes into the guide is copied to `guide/sb/pics/<blob id>.png` and added to `blobmap.json`.
- Solver modes (least to most power): **a** = guide rules without a test star, **b** = plus one-look test-star rules, **c** = plus a what-if of at most 3 steps (all three in `mode2.py`: `run_mode(grid, k, 'a'|'b'|'c')`), **d** = brute force (`solver_bt.py`, the truth). Every step of a–c, every new rule and every figure claim is checked against mode d. A board's level = the first mode that solves it.
- Checks before pushing engine changes: all `figures/*.py` (their asserts), `tests/mode12.py` (~2 s: every board in `data/mode12_boards.json` still solved in its level's mode; after adding a rule or fixing a bug also `--better`, ~45 s, to find boards that now solve a mode lower), `tests/regress.py` (~30 s), `tests/sound.py` (~6 min).
- After adding or changing a rule, or fixing a solver bug: suggest to Boaz running `tests/mode12.py --better` (finds boards that now solve a mode lower).
- New boards: add to `guide/docs/boards.md` and their data to `guide/sb/data/`.

## Working with Boaz

- Short replies; lead with the answer; no over-claiming. Cell notation r2c10, r2-4c10, r3-4c9-10.
- Follow the writing rules in `guide/docs/status.md` for any guide text.
- Commit as you go with clear messages; push at the end of the session. Keep `guide/docs/status.md` current.
- After any change to the guide doc: rebuild the web page and push it to the `gh-pages` branch (toolkit workflow F). Pushing to `main` alone does not update https://boaznahum.github.io/star-battle/.
