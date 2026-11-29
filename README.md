# star-battle

Star Battle puzzles: a solving guide and, later, a solver application.

| Folder | What it is |
| --- | --- |
| `guide/docs/` | Working docs for the guide: instructions, status, toolkit, saved boards |
| `guide/sb/` | Rule engine (`engine_k.py`), mode 1 backtracking solver (`solver_bt.py`), mode 2 rules-only solver (`mode2.py`), picture and puzzle builders |
| `guide/sb/figures/`, `puzzles/`, `tests/`, `coach/`, `kit1/`, `old/` | Figure scripts, Part 5 puzzle builds, tests, board coaching, the 1★ Meowdoku kit, superseded scripts |
| `guide/sb/data/` | Boards, marks and generated data (pickles) |
| `guide/sb/pics/` + `blobmap.json` | The guide's pictures by blob id (for the PDF) |
| `guide/text/` | Exported guide versions v0.3–v0.5b |
| `guide/archive/` | Pictures and outputs from earlier working sessions |
| `app/` | The future Python application |

The guide itself, *Star Battle: The No-Guessing Guide*, is a Claude Doc. It is based on Kris's guide (https://kris.pengy.ca/starbattle).

## Quick start

```bash
pip install -r requirements.txt
cd guide/sb
python3 -c "import _sb; from engine_k import *; import random; b=generate(8,2,random.Random(1)); print(b.g, solve_log(b)[0])"
python3 figures/fig_brown.py      # draws Figure 4.3d into out/ and checks it
python3 tests/regress.py          # the 1★ engine against 22 Meowdoku boards
```
