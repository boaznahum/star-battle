# Star Battle project: toolkit and workflows

How to rebuild the working folder and use every tool. Written 2026-11-24 (guide v0.5, rev 892); board workflow and mode d added the same day. PDF recipe (section 7) and `check_pdf.py` added 2026-11-27.

## 0. Setting up a new session (repo, from 2026-11-27)

Everything is in the repo under `guide/sb` (the old `/home/claude/sb`); nothing to download or rebuild.

- **Run every script from `guide/sb`:** `cd guide/sb && python3 figures/fig_brown.py`. Each script starts with `import _sb`, which puts `guide/sb` and its subfolders (`figures/`, `puzzles/`, `tests/`, `coach/`) on `sys.path`. In your own scripts use `_sb.SB`, `_sb.DATA` and `_sb.OUT` instead of fixed paths.
- **Layout:** core modules at `guide/sb/` (engine_k, solver_bt, mode2, pieces, render_k, shapes_k, build_k, short…); `figures/` figure scripts; `puzzles/` Part 5 puzzle builds and board files (`b6.py`); `tests/` regress, sound, gentest, find1, hunt; `coach/` board-coaching scripts; `kit1/` the 1★ Meowdoku kit; `old/` superseded scripts.
- **Data:** `guide/sb/data/` (generated boards `harvest_*.pkl`, `clean.pkl`, `found2.pkl`, `agree.pkl`, `k3shapes.pkl`, `ex/picked.pkl`, `ex8.pkl`, board files `b2.json`, `b6_raw.json`, `board5_marks_1125.txt`, `board6.json`, `m3.json`, `m4.json`; old outputs nothing reads any more: `found1.pkl`, `cc_new.pkl` (empty), `h8.txt` (a harvest log)). Scripts read it through `_sb.DATA`. **Scripts that make data** (`harvest.py`, `harvest2.py`, `clean.py`, `pick.py`, `agree.py`, `figures/polys.py`, `tests/find1.py`, `tests/hunt.py`, `old/showpick.py`, the screenshot readers) write through `_sb.data_out(name)`: to `out/data/` by default, and to `data/` only when run with `--save` (e.g. `python3 clean.py --save`). So test runs never change the committed data; use `--save` only when you mean to replace it, then commit.
- **Pictures:** `guide/sb/pics/<blob id>.png` + `guide/sb/blobmap.json` (all 70 pictures of v0.5, rev 986; the map lists only the pictures the guide uses now). New pictures go to `guide/sb/out/` (not in git); copy the ones that go into the guide to `pics/` and add them to `blobmap.json`.
- **Guide text versions:** `guide/text/` (v0.3–v0.5b markdown exports). The live guide is still the Claude Doc (section 5).
- **Old working files:** `guide/archive/` (pictures and outputs from earlier sessions, original folder names).
- `pip install pillow numpy --break-system-packages` if missing (`requirements.txt`). Fonts: DejaVu (`/usr/share/fonts/truetype/dejavu`).
- **Quick check:** `cd guide/sb && python3 -c "import _sb; from engine_k import *; import random; b=generate(8,2,random.Random(1)); print(b.g, solve_log(b)[0])"` → prints a grid and `True`.
- **Modes a, b, c:** `mode2.run_mode(grid, k, 'a'|'b'|'c', solution=..., placed=..., xs=...)`. Mode a uses only the rules without a test star and stops where only a test-star rule would help (Board 7 from his position: 3 steps, X r7c2, r6c1, r5c1). Since 2026-11-28 it also has sure part (any part, ch 3) and most and least (`rule_roomcount`, ch 8.2.2); mode b adds the one-look tests; mode c adds a what-if of at most 3 steps.
- **Levels test:** `python3 tests/mode12.py` (about 2 s): every board in `data/mode12_boards.json` has a level (a, b, c or d). Each board must still solve in its level's mode (else REGRESSION, the test fails); level-d boards only have their solution checked. **`--better`** (only after adding a rule or fixing a bug, Boaz 2026-11-28; about 45 s): also tries each board one mode lower and runs mode c on the level-d boards; if one solves: BETTER, lower its level. Every step is checked against mode d's stored solution. It prints the count, one line per board with its times, and the total. When Boaz asks how many boards it has, read the count from that file; when he asks to run it, run it and report the result and how long it took.
- **Full check:** every `figures/*.py` (their asserts recheck the claims against the solver), `tests/regress.py` (~30 s), `tests/sound.py` (~6 min).
- Scripts that read a screenshot (`read_screenshot.py`, `coach/read3.py`, `coach/read4.py`) take the image as an argument (`python3 read_screenshot.py <image>`); set N and the grid's pixel box in the script for each new screenshot. Screenshots are not kept in the repo.
- **Every generated file goes to `guide/sb/out/`** (pictures, temporary panels, `out/data/`); nothing a script makes lands elsewhere in the repo or in `/tmp`.

## 1. Tools in `guide/sb/`

| File | What it does |
| --- | --- |
| `solver_bt.py` | **Mode d** (fast backtracking). `BT(grid, k).solve(limit=2, placed=(), xs=(), max_seconds=None)` → `status` ('none' / 'unique' / 'multiple'), `solutions` (sets of (r, c)), `nodes`, `seconds`. Basic logic only (neighbours, full groups, open = need → stars, line room) plus guesses in the tightest group. `placed`/`xs` = Boaz's stars and X's, to test his position. `BT.check(sol)` checks a solution independently. Timing: Puzzle 1 < 0.01 s, Puzzle 2 0.9 s, 15×15 3★ board 78 s. Use it instead of `Board.count_solutions`, which is too slow above 12×12. Command line: `python3 solver_bt.py <board.json> [k]` (grid as `grid` or `G`; k from the file or the argument), e.g. `python3 solver_bt.py data/board6.json 2`. |
| `engine_k.py` | The k★ rule solver (the guide's rules). `Board(grid, k)`: grid is a list of strings, one letter per region. `count_solutions(limit)` (slow on big boards: use `solver_bt`), `solution_cells()`. `State(b, cand, placed)`: open cells and stars; `need(gid)`, `open(gid)`, `groups()` → (gid, open cells, need), `place(x)`, `broken()`. `capacity(st, cells)` = room. `tilings(cells, n, S)` = 2×2-box tilings (no overlapping boxes). Rules: `rule_single`, `rule_forced`, `rule_exclusion` (tech exclusion/shape/pressured), `rule_forced_pressure`, `rule_squeeze` (and `finned=True`), `rule_counting(which=('nblock','lineblock','leftover'))`, `rule_shapeblock`, `rule_frame`, `rule_crosscount`, `rule_revleft`, `either_or`, `whatif`. `find_step(st)` tries them in book order; `apply(st, step)` **mutates st** (don't assign its result); `solve_log(b, use_either=False)` = rules only → (True / None if stuck, [(state_before, step)]). `whatif` tries every open cell: very slow on 15×15. `generate(n, k, rng)` → a random Board with one solution. Cells are (r, c), 0-based; group ids ('row', i), ('col', i), ('reg', letter). |
| `shapes_k.py` | Shape analyser: `analyse(cells, s)` → ways, stars, X's inside and outside; `CATALOGUE` (Kris's shapes); `polyominoes(n)`, `catalogue_for(s, sizes)`, `best_tiling`, `draw_sheet(items, path, s, cols)` for the chapter 5 shape pictures. |
| `render_k.py` | `draw(grid, path, cats=, xs=, new_xs=, light_xs=, new_cats=, frames=, what_cats=, what_xs=, numbered=[((r,c), n, 'x'|'cat')], colors={letter: hex}, title=, cs=)`. Black stars = `cats`, red stars = `new_cats`, dark-grey X = `xs`, red X = `new_xs`, light-grey X = `light_xs`, blue ring + blue X = what-if, black frames = key cells. `draw_fragment(rows, path, …)` for a piece of a board ('.' = white cell). |
| `short.py` | `sc(cells)` → short notation (r2-4c10, r3-4c9-10, …). |
| `build_k.py` | `Builder(grid, k, names, colors)`: solves from the empty board, checks every step against the solution (from `solver_bt`; Board 4, 15×15 3★, builds in about 1 s), merges steps into moves, writes long-form text, and `build(out, per=6)` draws start, step pictures (numbered red badges) and the solved board. Returns moves, pics (items: number, text, rule tag, level), level, hardest rule. `RULE` maps each tech to its guide tag (v0.5 chapters). |
| `build_short.py` | `ShortBuilder`: the same with short-notation step text (the form the guide uses). |
| `harvest2.py`, `clean.py` | Find practice examples for advanced rules on generated boards: a position where the rule gives an X that the simpler rules can't (`clean.py` checks against every simple deduction). Input `harvest_*.pkl` (generated boards), output `found2.pkl` / `clean.pkl`. |
| `gen_logic.py` | **Generate a board a logic level solves** (2026-12-06): `python3 gen_logic.py N K --level easy|a [--seed S] [--seconds T] [--name NAME]`. Random solution + random regions, then hill climbing on the regions until the level's solver finishes from the empty board (that proves one solution; mode d checks again). `easy` = basic rules only (single, forced, region in one line, line in one region); `a` = mode a. Draws the unsolved board, every region its own colour, to `out/gen/NAME.png` (+ `.json`). Times: 10×10 2★ easy ~1 s, 14×14 3★ easy ~2.5 min. Use this, not `engine_k.generate`, for 14×14 and up (`generate`'s uniqueness check is too slow there). |
| `levels.py` | Our named levels (2026-12-07): `category(grid, k)` → (Easy/Medium/Tricky/Hard/Expert, mode, A, run); A = mode a steps beyond the basic rules. `python3 levels.py ROW1,ROW2,... K`. Used by `site_stats.py` (Ours column) and `gen_logic.py --level medium|tricky|hard`. |
| `site_stats.py` | **Our level vs the r/starbattle site's rating** (2026-12-06): `python3 site_stats.py add NAME K ROW1,ROW2,... --rating Easy [--site-steps N --site-strategies M] [--source TEXT] --save` (or `--json FILE`): checks one solution, runs modes a, b, c from empty, stores level, steps, rules, hardest rule level (`build_k.LEVEL`), test-star steps, what-ifs and their depths in `data/site_boards.json`. `python3 site_stats.py table` → the markdown table in `boards.md`. |
| `pick.py` | First good example of each basic rule from the generated boards → `ex/picked.pkl`. |
| `agree.py` | Either-or examples where both ways agree (ch 13). |
| `read_screenshot.py` | Reads a board screenshot: finds thick region borders and flood-fills regions, finds stars and X's. Run `python3 read_screenshot.py <image>`; set N and the grid's pixel box (x0, x1, y0, y1) in the script first; on the app's dark screenshots use border threshold `>=5` and a ±22 px mark window. Borders between similar colors can be missed: then sample each cell's color and split regions by color. Check the result by eye. |
| `diagram_verify.py` | Template for a hand-made diagram (chapter 9 figures): builds the before / after / every-solution pictures **and checks by trying every placement** that the red X's never get a star and that plain exclusion doesn't explain them. Copy and change `rows`, `C` and `stars`. |
| `make_pdf.py` | PDF from the Docs **HTML** export plus local pictures (`blobmap.json`, `pics/`) through headless Chrome. Title and file name come from the guide's first heading (fixed 2026-11-27; no longer Meowdoku). Stops if a picture is missing; prints "LINK NOT FOUND" for a Contents link it can't match. `python3 make_pdf.py [out.pdf]`. |
| `check_doc_pics.py` | Checks that the doc's pictures are in git: `python3 check_doc_pics.py <export.html or .md>` lists every `blob/<id>` the doc uses and says which are missing from `pics/` + `blobmap.json` (and which mapped pictures the doc no longer uses). A blob id never changes its picture, so matching ids = matching pictures. Run it after every export; fetch only the missing ones. |
| `check_pdf.py` | Checks a built PDF against `pdf/guide.html`: picture count, every internal link has a target, and **links are clickable in the PDF** (internal link areas = HTML internal links, each lands on a real page; every outside web address kept). Prints ALL OK or the problems. `python3 check_pdf.py pdf/<name>.pdf`. |

Also in `guide/sb/` (`figures/`, `puzzles/`, `tests/`, `kit1/`): figure scripts (`fig_red.py` red step pictures, `lsteps.py` the L step pictures, `tilefig.py`, `stepfig.py`, `k3sheet.py`, `polys.py`, `exfigs.py`, `fig_see.py` Figure 5.2, `fig9b.py` Figure 9.5, `fig_quick.py` Figure 4.3b, `fig_quick_v.py` Figure 4.3c), the puzzle-picture builds `p1build.py` + `p1draw.py` (Puzzle 1) and `p2s.py` + `data/b2.json` (Puzzle 2), `find1.py` (1★ pattern search with `kit1/engine.py`), `regress.py` (the k=1 engine against the 22 Meowdoku boards), `sound.py` (tests each counting rule never gives a wrong X). `gentest.py`, `hunt.py` (generated 2★ boards where mode b is stuck and `pieces.py` gives the next X; `python3 tests/hunt.py <seed> <n> <k> <seconds>`, writes `out/data/hunt_<n>_<k>_<seed>.pkl`, or `data/` with `--save`). `harvest.py <n> <count> <seed>` makes generated boards (`harvest_<n>_<seed>.pkl`). `kit1/puzzle_build.py <name> <board.json> <out>` is the 1★ puzzle builder. Superseded scripts in `old/` still run but are not maintained.

## 2. Workflow A: every board Boaz pastes (his flow, updated 2026-11-27)

1. **Read it:** `python3 read_screenshot.py <image>` from `guide/sb` (set `N` and the grid's pixel box first; threshold `>=5` on the app's dark screenshots). Check the result cell by cell against your own reading of the picture; ask when a color is unclear. (Board 7: N=10, box x 44-1246, y 166-1441.)
2. **Save it:** `guide/sb/data/board<N>.json` (`grid`, `k`, `marks`: `*` star, `.` X, `_` open; `colors` sampled) and an entry in `guide/docs/boards.md` (size, k, date, grid, regions and colors, files, status). Commit and push.
3. **Mode d from the empty board:** `python3 solver_bt.py data/board<N>.json` or `BT(grid, k).solve()` → must be 'unique'. Keep the solution.
4. **Mode d on his position:** `BT(grid, k).solve(placed=stars, xs=xs)`. List his wrong stars and the X's on solution stars, or say there are none.
5. **Modes a, b, c from his position**, in that order (`mode2.run_mode`, then `mode2.report`); the first that solves gives the board's **level** (d if none does). For the run you show him: the step list, one picture per step (`render_k.draw`: blue = test star and what it blocks, black frames = the cells that matter, red = the step's new X or star), and a picture of where it stops or of the solved board. If he has mistakes, run from his last right position or the empty board.
6. **Answer:** only the next step, with its rule and chapter (and a picture when it helps), unless he asks for more.
7. **If mode a, b or c solves it:** add the board (and his position, if it was from his position) with its level to `guide/sb/data/mode12_boards.json`, run `python3 tests/mode12.py`, commit and push, and **ask him whether to add the board to the guide** (Part 5, workflow B).
   **If even mode c gets stuck (level d):** say so plainly and **discuss it with him until you are both sure no mode solves it** (a rule we have but in the wrong order, a step he sees that the engine misses, a missing rule). Don't hunt for a new rule without his OK. A level-d board can still join the levels test (with `--better` it shows when a new rule solves it).
8. **When the board is finished, ask whether to add it to Part 5** (workflow B). Don't wait for him to bring it up.

When he asks only about one region's tiling, check only that region (`shapes_k.analyse`), not the whole board.

**When he asks to check ("check", "check state"; Boaz, 2026-11-28):** steps 1, 2 and 4 only. Mode d on his position: a solution → his marks are valid; none → solve the empty board with mode d and list his stars off the solution and his X's on solution stars, and draw his position with those marks in red (`render_k.draw`, `new_cats` = wrong stars, `new_xs` = wrong X's). Then ask him whether to assume his position was reached with mode a and compare it with mode a from the empty board (his marks the solver lacks, and the other way, picture: black = solver, red = only his). Stop there unless he asks for more.

## 2c. Workflow F: guide → web page (GitHub Pages, Boaz, 2026-11-29)

The public reading copy: **https://boaznahum.github.io/star-battle/**, one page, every "ch 8.2.2" a jump link to that exact section. GitHub Pages serves the **`gh-pages` branch, folder `docs/`** (Settings → Pages; the repo is public). Pushing to `main` alone does NOT update the page.

**Part of every session that changes the guide (Boaz, 2026-11-30):** after any doc edit, rebuild the page and publish it to `gh-pages`, without being asked.

1. Export the Claude Doc as HTML (Docs export tool, format html) to `guide/sb/out/site/export.html` (decode `bytes_b64` with Python; the result may be saved to a file: its second text item is the JSON).
2. `python3 make_site.py out/site/export.html` → `docs/index.html` + `docs/pics/` (only the pictures used). It reports broken contents links. Check `git diff docs/` shows only the expected changes.
3. Publish: `python3 make_site.py out/site/export.html --publish`. It commits `docs/` on the session branch, pushes it, then merges the branch into `gh-pages` (worktree `out/site/gh-pages`) and pushes. `gh-pages` is only merged into, never edited directly. The page updates within a minute or two.
4. Check the Pages run: `gh api "repos/boaznahum/star-battle/actions/runs?per_page=3" --jq '.workflow_runs[]|[.name,.head_branch,.status,.conclusion]|@tsv'` → `pages build and deployment`, success (this sandbox can't open github.io).
5. Then the PR to `main` as usual, or merge to `main` directly when Boaz says so (`main` and `gh-pages` should hold the same `docs/`).

## 3. Workflow B: add a solved board to Part 5

1. Grid, region names and colors (sample from the screenshot, lighten if dark) into a script like `p2s.py`.
2. `ShortBuilder(grid, k, names, colors).build('out/pN', per=7)`: it solves from the **empty** board and asserts every step is true. Read every step text; fix jumps by hand (the reason must be in the step; refer to the shape).
3. Upload the pictures (section 5), write the section: title with size, star count and level; "Try it yourself first"; start picture; numbered steps with rule tags; pictures every ~7 moves with the list under each; solved board; one-line lesson; Contents link; back link.
4. Update `guide/docs/boards.md` and the version history.

## 4. Workflow C: an example for a rule

- **Generated board:** `generate(n, 2, random.Random(seed))` many times → keep boards → `solve_log` → find a step with the wanted tech (`pick.py`), or one that only that rule explains (`clean.py`). Label it "Practice board (8×8, 2★)".
- **Hand-made diagram:** copy `diagram_verify.py`; it fails with an assert if the example is wrong or if plain exclusion already explains it.
- Before writing: one solution, the shown X's are true, the claimed rule is the simplest that works.

## 5. Doc and picture recipes

- Guide: Claude Doc https://claude.ai/artifact/MtB5GgCvQR2D5ofCeFyKbD, container `{"kind":"project","id":"a91be9df-336f-4cf4-8b6d-91bee0a125c8"}`, body node `630d7431-51f9`, tab/file id `6767c510-4cd1`.
- Find text: `read` with ref `{"object":"node","id":"630d7431-51f9"}`, `engine:"prose"`, payload `{"kind":"search","text":…}` (or `"pattern"`, ≤ 256 characters; case-insensitive). A search on the file ref returns nothing. Boaz's notes: search "Boaz".
- Edit: `update` ops. A whole-block `replace`/`delete` needs `ifHash` + `ifRev`; `"as":"text"` keeps block ids (use it for headings so Contents links stay valid). `find` must be unique; a find can't cross table cells (use a chars range from a search hit). Links only in whole-block markdown inserts or replaces.
- Suggestions (when Boaz wants to review first): the same `update` with `"suggest":true` in the payload. Pictures can't be suggested: add them after he accepts. He can tell Claude "accept" in chat: read `{"kind":"suggestions"}` for `asOf`, then an `update` with op `{"op":"decide","suggestId":…,"verdict":"accept","asOf":…}`.
- Picture: `mcp__claude-artifacts__upload_asset` (slug above, `shared_live: "public"`, `artifact_title: "Star Battle: The No-Guessing Guide"`) → `batch` create `{"verb":"create","object":"blob","engine":"blob","payload":{"asset":<opaque_id>}}` → insert `![alt](blob/<minted>)`. Copy the PNG to `pics/<minted>.png` and add it to `blobmap.json`. **Never guess an asset id.**
- Export: `export` format markdown or html; the result JSON has `bytes_b64`; decode with Python.
- Back up after each batch of changes: guide markdown + pics + blobmap + scripts in a zip.

## 6. Rule tags (tech → guide chapter, v0.5)

single 2a · surepiece (not yet in the guide) · exclusion 3 · forced 4 / 4b · shape 5 · regioninline / lineinregion 5d · pressured, forcedpressure 6a · squeeze 6b · nblock1/2 8 · shapeblock 8a · finned 8b · lineblock 9 · leftover 10 · revleft 10a · frame 11 · crosscount 11a · eitheror, whatif 13.

## 7. Workflow D: guide → PDF (done 2026-11-27, v0.5: 86 pages, 72 pictures, 66 + 14 links, ALL OK)

Work in a scratch folder outside the repo: copy in `guide/sb/make_pdf.py`, `check_pdf.py` and `blobmap.json`, and link the pictures (`ln -s <repo>/guide/sb/pics pics`). Every picture of v0.5 is already in `pics/`, so step 2 is needed only for pictures added since.

1. **Export:** `mcp__Claude_Docs__export` with the container and file above, `format:"html"`. The result is too big for chat and is saved to a file: it is a JSON list; item 1's `text` is JSON whose `data.bytes_b64` is the HTML. Decode it to `export.html`.
2. **Pictures:** list the unique `blob/<id>` in `export.html` (in order). For each: `mcp__Claude_Docs__read` ref `{"object":"blob","id":"<id>"}` → `value.asset`; then `mcp__claude-artifacts__read_asset` (slug above) → the PNG is saved under `/tmp/claude-tool-results/…/mcp-claude-artifacts-blob-<timestamp>-….png`. Call them in the same order as the id list and sort the saved files by the timestamp to pair them; spot-check a few with `sha256sum` against the `sha256` that `read_asset` reports. Save as `pics/<id>.png` and write `blobmap.json`. This is the slow part (~70 pictures = ~140 calls in parallel batches); fetch only ids not already in `guide/sb/pics`.
   Before fetching: `python3 <repo>/guide/sb/check_doc_pics.py export.html` lists only the pictures that are not yet in git; usually none.
3. **Build:** `python3 make_pdf.py` → `pdf/<Title>.pdf` (title from the guide's first heading).
4. **Check:** `python3 check_pdf.py pdf/<name>.pdf` must print ALL OK. Then check that each link lands on its heading (compare each link target page's text with the heading; ignore "fi" ligatures in extracted text), and look at one or two pages rendered with `pdftoppm -r 50`.
5. **Back up (every conversion, Boaz 2026-11-29):** copy `export.html` to `guide/text/guide_v<version>_<date>.html`, commit and push. With `guide/sb/pics/` and `blobmap.json` this is enough to rebuild the guide if the Claude Doc is lost.
6. **Deliver:** send the PDF only (Boaz replaces his shared Drive file with it; no pictures zip, no Drive upload) with SendUserFile, with steps to save on a phone (tap the file → Share / Download → Save to Files / Downloads).
