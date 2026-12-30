# Star Battle real boards (Boaz's games)

**Level** of a board = the first mode that solves it (Boaz, 2026-11-28): **a** rules without a test star · **b** plus the one-look test-star rules · **c** plus a what-if of at most 3 steps (ch 13) · **d** brute force only (no logic mode finishes it). Boards are in the levels test (Board 3 left out: mode c takes about 4 minutes on it) (`guide/sb/tests/mode12.py`, `data/mode12_boards.json`).

Transcription: one letter per region, rows top to bottom. Cells are rXcY, 1-based, in the guide; the engine uses (r, c) 0-based. Check with `solver_bt.py` (mode d: `BT(grid, k).solve()`), then `mode2.py` (guide rules only). To add a board to Part 5, see `guide/docs/toolkit.md`, workflow B. Board files and positions live in `guide/sb/data/` and `guide/sb/puzzles/` (named per board below).

## Our level vs the r/starbattle puzzle maker's rating
Goal (Boaz, 2026-12-06): learn their level system. **Our named levels** (Boaz, 2026-12-07, `sb/levels.py`): A = mode a steps beyond the basic rules (sure part + counting). Easy A = 0 · Medium A 1–4 · Tricky A 5–9 · Hard A ≥ 10 or test stars (mode b) · Expert what-if (mode c) or level d. "Ours" column below; ≠ = differs from the site. **Collecting, not concluding** (Boaz, 2026-12-08): Board 15 (A = 16, sure part only) was rated Tricky, so the A rule is under review. Sure part and counting steps (by tier: 1 simple, 2 pieces, 3 most and least, 4 forecasting) are shown raw; rows sorted by the site's rating. Every board entered there (ours or theirs) is recorded with `sb/site_stats.py add ... --save` → `sb/data/site_boards.json`; `python3 site_stats.py table` prints this table. **The site takes only 1★ and 2★** (it refused 14×14 3★ Board 12, 2026-12-06). Board 10 (10×10 1★) was not rated.

| Board | Size, k | Site rating | Ours | A | Sure part | Counting t1/t2/t3/t4 | Site steps, strategies | Mode | Steps | Test-star steps | What-ifs (depths) | Rules |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Board 11 | 10×10, 1★ | Easy | Easy | 0 | 0 | 0/0/0/0 |  | a | 14 | 0 | 0 | Single cell 10, Region in one line 3, Line in one region 1 |
| Crumpet Blast (u/Remarkable-Fix4720) | 6×6, 1★ | Medium | Hard ≠ |  | 2 | 0/0/1/0 |  | b | 13 | 2 | 0 | Single cell 6, Sure part 2, Pressured exclusion 2, Line in one region 1, Region in one line 1, Crossing count 1 |
| alt-d-to-url's puzzle | 9×9, 2★ | Tricky | Tricky | 6 | 5 | 1/0/0/0 |  | a | 25 | 0 | 0 | Single cell 10, Forced star 8, Sure part 5, Region in one line 1, N-block 1 |
| Cat 8 (u/alt-d-to-url) | 9×9, 2★ | Tricky | Tricky | 7 | 7 | 0/0/0/0 |  | a | 27 | 0 | 0 | Single cell 11, Forced star 7, Sure part 7, Line in one region 2 |
| Daily 1* Dec 8 | 7×7, 1★ | Tricky | Tricky | 7 | 5 | 2/0/0/0 |  | a | 17 | 0 | 0 | Single cell 7, Sure part 5, Region in one line 3, N-block 2 |
| Board 14 | 10×10, 2★ | Tricky | Tricky | 9 | 9 | 0/0/0/0 | 47, 11 | a | 30 | 0 | 0 | Single cell 15, Sure part 9, Forced star 5, Line in one region 1 |
| Board 15 | 10×10, 2★ | Tricky | Hard ≠ | 16 | 16 | 0/0/0/0 |  | a | 39 | 0 | 0 | Sure part 16, Single cell 15, Forced star 5, Region in one line 2, Line in one region 1 |
| Puzzle 47 (u/FI_Stickie_Boi) | 10×10, 2★ | Hard | Hard | 11 | 10 | 1/0/0/0 |  | a | 31 | 0 | 0 | Single cell 16, Sure part 10, Forced star 4, N-block 1 |
| Puzzle 48 (u/FI_Stickie_Boi) | 10×10, 2★ | Hard | Hard | 14 | 12 | 2/0/0/0 |  | a | 35 | 0 | 0 | Single cell 13, Sure part 12, Forced star 7, N-block 1, N-block 1, Region in one line 1 |
| Cat 12 (u/alt-d-to-url) | 11×11, 2★ | Hard | Hard | 14 | 13 | 0/0/1/0 |  | a | 37 | 0 | 0 | Single cell 15, Sure part 13, Forced star 6, Region in one line 2, Most and least (N-block) 1 |
| Board 9 | 10×10, 2★ | Hard | Hard | 16 | 14 | 2/0/0/0 | 51, 12 | a | 36 | 0 | 0 | Sure part 14, Single cell 14, Forced star 6, N-block 2 |
| Board 13 Banbake | 7×7, 1★ | Hard | Hard |  | 3 | 1/0/1/0 |  | b | 18 | 5 | 0 | Single cell 7, Pressured exclusion 4, Sure part 3, Region in one line 1, Frame block 1, Leftover 1, Squeeze 1 |
| Start (u/FI_Stickie_Boi) | 10×10, 2★ | Expert | Expert |  |  |  |  | d |  |  | 0 |  |

Site boards (read from Boaz's screenshots 2026-12-06, readings confirmed by Boaz) live only in `data/site_boards.json` and the levels test, not as sections below. **Start** (Expert) is level d: mode a stops after 2 steps, b after 3, c after 4 — to discuss with Boaz.

## Puzzle 1 — 10×10, 2★ (saved 2026-11-22)
**Level:** empty board **b** (mode a stuck after 20 steps). In the levels test.
Status: in the guide as Part 5 Puzzle 1 (solved from the empty board, short-notation steps, hardest rule: N-block, ch 8). Also the real board behind many Part 1–2 examples (1×3, S shape, region in one column, pressured exclusion on tan, the green and column 2 forced stars). Pictures rebuilt with `p1build.py` (red = this step).
Regions: P purple (big, top left), A grey-green (r1c4-6), G green (top right), S slate (small S shape), B blue (r5-8c3), M mauve (small S shape), T tan, Q teal (r6-8c1), R rose (bottom left), Y grey (bottom right).
Picture colors (sampled from the screenshot, lightened 30%): P #8c7b9f, A #889490, G #819f93, S #828999, B #7b85a0, M #94838d, T #9e977d, Q #81959e, R #9a7c88, Y #91868c.
```
GRID = ["PPPAAAGGGG",
        "PPPPGGGSGG",
        "PPPPPPSSGG",
        "PPPPPPSGGG",
        "PPBPMTTGGG",
        "QPBPMMTTTT",
        "QRBPRMYYTT",
        "QRBPRYYYTT",
        "RRRRRRRYTY",
        "RRRRRRYYYY"]
```
Checked: one solution. Boaz's screenshot (10 stars placed, many X's) had no wrong X.

## Puzzle 2 — 14×14, 3★ (saved 2026-11-22)
**Level:** empty board **a** (54 steps). In the levels test.
Status: in the guide as Part 5 Puzzle 2 (solved from the empty board, 42 moves, Beginner: forced stars, exclusion, region in one line), text and pictures uploaded. Built with `p2s.py` + `b2.json` (`ShortBuilder`). Steel blue is also the k = 3 tiling example (Figures 4.3 and 5.6).
Transcribed automatically from the screenshot (`read_screenshot.py`, thick-border flood fill). Boaz's screenshot: 21 stars, no wrong X.
Regions: A light teal (top), B steel blue (path, cols 10–12), C lilac (top right), D cream (left), E mint, F taupe, G lavender, H light grey, I olive, J peach, K green (bottom right), L rose, M periwinkle, N pink (bottom).
Colors: A #cee0e2, B #b9c9d9, C #dbcbd6, D #f4ecbd, E #ecf7e7, F #d6c9c3, G #e5e4f4, H #e3dfde, I #cfcb9b, J #f1d4b6, K #c4dbbe, L #eabdc0, M #bfbedd, N #fbd8dc.
```
GRID = [
        "AAAAAAAAABCCCC",
        "ADEEFAAAABCCCC",
        "ADEEFFGHABBBCC",
        "ADEEFFGHHHCBCC",
        "DDEEFFGHHCCCCC",
        "DDDEFFGHICCCCC",
        "DDDEFFGHIIIIII",
        "DDDEFFGHJJIIII",
        "DDDEFGGHHJJKII",
        "DLDDDGGHHJKKKI",
        "DLLLLMGMHJKKKK",
        "DDLNNMMMMMKKKK",
        "NNNNNNMMMMMKKK",
        "NNNNNNNNNNNKKK"
]
```
Checked: one solution (mode d: 0.9 s).

## Board 3 — 15×15, 3★ (saved 2026-11-24)
**Level:** empty board **d**: mode a and mode b stuck after 14 steps; mode c (what-if ≤ 3 steps) adds 6 what-if X's (r2c10, r2c7, r5c6, r5c11, r7c11, r7c12) and is still stuck after 22 steps (217 s; mode d 58 s).
Status: not in the guide. Mode d: one solution (78 s). **Mode b (guide rules only) gets stuck after 14 steps** with 3 stars (r7c6, r7c8, r9c7) and 38 X's; every step agrees with mode d. Not yet classified Logic-only or Trial (mode c not built). The stuck position is the next thing to study: find the step Boaz would take there and why mode b misses it.
Boaz's screenshots that day had mistakes: stars r5c13 and r7c14 wrong; X's on solution stars r4c12, r6c13, r6c15, r7c4, r8c13, r8c15, r15c12. A later try with pink stars r6c8, r7c6, r8c8 has no solution: r6c8 is an X outside from the blue-grey tiling (green piece [r5c7-8]).
Transcribed with `read_screenshot.py` (N=15, threshold 5) plus a color split: the thick borders between the big green (D), grey-green (N) and slate (O) were missed, so those cells were split by sampled color. Checked cell by cell against the screenshot.
Regions: A mauve-grey (top left), B tan (top), C blue (top, r1c7-12), D green (right edge, column 15 and more), E green (top middle), F mauve (right), G blue-grey (r3c7: r3c7-9, r4c6-9, r5c7-8), H tan (left), I pink (middle), J purple (middle), K blue-grey (left), L pink (right), M purple (bottom left), N grey-green (middle), O slate (bottom).
Colors: not in the repo (the session file `b3/colors.json` was not kept); resample from the screenshot if needed.
```
GRID = ["AAABBBCCCCCCDDD",
        "AAABBCCCEECCFDD",
        "AABBBBGGGEEEFFD",
        "ABBABGGGGEFEFDD",
        "AAAABBGGEEFFFDD",
        "HAABBBBIEEEFFDD",
        "HHHHBIIINNFFFFD",
        "HHHHBJIINNNNFDD",
        "HKHKJJINNLNLLDD",
        "HKKKKJJJNLLLLLD",
        "KKKJJJOJNLLLLDD",
        "KKKJJJOONNLLLDD",
        "MMKMJOONNNNDDDD",
        "MMMMMMOOOONNNDD",
        "MMMMMMOOOOOOOOD"]
```
Solution (mode d, 68 s; stars per row, 1-based columns): 1: 6,8,10 · 2: 2,4,12 · 3: 7,9,14 · 4: 1,5,12 · 5: 3,7,9 · 6: 11,13,15 · 7: 4,6,8 · 8: 2,13,15 · 9: 5,7,11 · 10: 1,3,14 · 11: 5,8,10 · 12: 1,3,13 · 13: 9,11,15 · 14: 2,4,6 · 15: 10,12,14.

## Board 4 "Genius 10" — 15×15, 3★ (saved 2026-11-24)
**Level:** empty board **a** (48 steps). In the levels test. His position isn't in the repo.
Status: not in the guide. Mode d from scratch: one solution (under 0.1 s). Boaz's position (17 stars, 108 X's): no mistakes. **Mode b: solved** from his position (29 steps) and from the empty board (48 steps: 27 forced, 18 single, 2 region-in-one-line, 1 exclusion) → Logic-only, Beginner.
Transcribed by eye from zoomed crops plus sampled colors (same palette as Puzzle 1; one color can cover two regions, split by thick borders). Marks read automatically (dark-pixel count per cell).
Regions: A blue (big, top left), B teal (left: r3c3-4, r4c2-3, r5c3, r6c2-3), C green (top middle: r2c8, r3c7-9, col 7-8), D teal (middle: r5c5-6, r6-7c4-6, r8c6), E tan (big, right), F tan (top strip: r1c11-15, r2c11, r2c13), G purple (middle), H purple (left: r9c3-6, r10c3,5, r11c3), I slate, J grey-green, K mauve (r8-12c1), L green (big, bottom left), M grey (bottom right), N violet, O rose.
Colors: A #7b85a0, B #81959e, C #819f93, D #81959e, E #9e977d, F #9e977d, G #877e99, H #877e99, I #828999, J #889490, K #94838c, L #819f93, M #91868c, N #8c7b9f, O #9a7c88.
```
GRID = ["AAAAAAAAAEFFFFF",
        "AAAAAAACEEFEFEE",
        "AABBAACCCEEEEEE",
        "ABBAAAACEEEEEEE",
        "AABADDCCEEEEEEE",
        "ABBDDDCCGIEJEEE",
        "AAADDDCGGIEJJJE",
        "KAAAADCGIIIMJJE",
        "KLHHHHGGIMMMJJM",
        "KLHLHLLGGMMMJMM",
        "KLHLLLLLGNMMMMM",
        "KLLLLLLGGNNNMMM",
        "LLLLLLLONNMMMMM",
        "LLLLLLOOOOOOMMM",
        "LLLLLLLOOOOMMMM"]
```
Solution (stars per row, 1-based columns): 1: 4,6,15 · 2: 2,11,13 · 3: 4,7,9 · 4: 2,11,13 · 5: 6,8,15 · 6: 2,10,12 · 7: 4,6,8 · 8: 1,11,14 · 9: 3,7,9 · 10: 1,5,13 · 11: 3,10,15 · 12: 1,8,12 · 13: 5,10,14 · 14: 3,7,12 · 15: 5,9,14.

## Board 5 — 15×15, 3★ (saved 2026-11-24)
**Level:** empty board **a** (56 steps); his position **a** (39 steps). Both in the levels test.
Status: in the guide as two real-board examples: Figure 4.3d (green region C, r1-3c8-9; r2-4c10, takes 4 boxes for 3 stars; test stars give X's on r2c9, r3c9; the app called it "region 14" and showed it brown when highlighted) and, as suggestions waiting for Boaz (rev 923), ch 8 N-block examples: columns 11-15 counting regions (D, G, H, J, O; X r1c10, r8c10, r9c8) and columns 6-10 counting needs (B 1, C 3, F 3, I 1 = 8; same X's).
Mode d: one solution (0.3 s). Boaz's position (11 stars, 80 X's): no mistakes.
Transcribed with a thick-border flood fill (dark pixels < 130, border if ≥ 5 dark pixels across, cell box x 44-1245, y 188-1460). **Colors are not reliable on this board:** Boaz used the app's Highlight, so some cells (r10c4-5, r12c1, region J, r9c4) show tan or other colors that are not their region's. Trust the borders.
Regions: A green (big, top left), B grey-green (r1c6-7, r2-4c7, r5c5-7), C green (r1c8-9, r2-3c8-10, r4c10), D purple (top right), E slate (left), F mauve (middle), G small purple (r4c13-14, r5c12-14, r6c12, r7c11-12), H grey-blue (middle right), I pink (r7c5-7, r8c5, r9c5-7, r10c7-9, r11c8), J tan-highlighted (r8c15, r9c14-15, r10c11-15, r11-12c11,15), K rose (left), L blue (r10c6 … r15c6-7), M mauve strip (r10c10, r11c9-10, r12-14c9), N purple (bottom left), O grey-blue (bottom right).
```
GRID = ["AAAAABBCCDDDDDD","AAAAAABCCCDDDDD","AAAAAABCCCDDDDD","EAAAAABFFCDDGGD","EEAABBBFFFDGGGD",
        "EAAAAAFFFFFGHHD","EEAAIIIFFFGGHHD","EEEAIFFFFHHHHHJ","KEEAIIIHHHHHHJJ","KEKKKLIIIMJJJJJ",
        "KKKNNLLIMMJOOOJ","KNNNNNLLMOJOOOJ","NNNNNNLLMOOOOOO","NNNNNLLLMOOOOOO","NNNNNLLOOOOOOOO"]
```
Boaz's position used for the ch 8 examples: stars r1c6, r5c5, r5c12, r7c5, r9c5, r10c10, r11c6, r12c9, r13c7, r14c9, r15c6. **Files:** grid and position (`GRID`, `STARS`, `XS`, 80 X's) in `guide/sb/puzzles/b6.py` (named after the session's file; it is Board 5), screenshot colors in `guide/sb/data/b6_raw.json`, marks of 2026-11-25 in `data/board5_marks_1125.txt`. Mode b from this position (2026-11-27): solved in 48 steps.
Solution (stars per row, 1-based columns): 1: 3,6,13 · 2: 8,10,15 · 3: 2,4,12 · 4: 7,10,14 · 5: 2,5,12 · 6: 7,9,14 · 7: 1,5,11 · 8: 3,8,14 · 9: 1,5,12 · 10: 8,10,15 · 11: 1,3,6 · 12: 9,11,15 · 13: 4,7,13 · 14: 2,9,11 · 15: 4,6,13.

## Board 6 — 10×10, 2★ (saved 2026-11-26)
**Level:** **d** from the empty board and from his position: mode c (what-if ≤ 3 steps) still gets stuck (28 / 14 steps).
Status: in the guide as the ch 6b real-board example (Figure 6.3a, squeeze on r2c3, blob 58e5a133-4393). Boaz's app said no pure logic left and a what-if is needed. Mode d: one solution (0.01 s); Boaz's position (3 stars r5c3, r6c5, r7c9; 35 X's): no mistakes. **Mode b from his position: 3 steps (squeeze X r2c3, squeeze X r3c3, finned N-block X r2c5), then stuck.** Counting pieces (`pieces.py`) then gives X r1c5, r8c5 (columns 2–4 need 5: blue 2 + light blue's piece [r2-3c4] 1 + purple 2); after 2 more steps stuck again. Not yet classified.
Transcribed with the thick-border flood fill (N=10, box x 44-1245, y 160-1432); r2c3 was highlighted by Boaz (tan), not a region color.
**Files:** `guide/sb/data/board6.json` (`G` = grid; `marks`: `*` star, `.` X, `_` open). Colors (sampled, lightened 30%) in `guide/sb/figures/fig_squeeze6.py`: A #a2a9bc, B #b4a8af, C #b8a3ab, D #a6b4bb, E #b2aaae, F #abb4b1, G #a7acb7, H #bbb6a4, I #aea2bb, J #a6bbb3.
Regions: A blue (top left), B mauve (middle), C rose (top right), D light blue (r2c4-5, r3c4, r4c4-6), E mauve-grey (left, r4-7c1), F grey-green (r5c2-4, r6c3-5), G grey (column 6 and bottom), H tan (r6-7c7, r7c8-9), I purple (bottom left), J green (bottom right).
```
GRID = ["AAAAABCCCC","AAADDBCCCC","AAADBBBBCC","EEADDDBBCC","EFFFBBBBBC",
        "EEFFFGHBBB","EIIIIGHHHJ","IIIIIGJJJJ","IIIIIGJJJJ","IIIIGGGGJJ"]
```

## Board 7 — 10×10, 2★ (saved 2026-11-27)
**Level:** his position **c**: mode a stops after 3 steps, mode b after 4 (X r7c2, r6c1, r5c1, r7c3); one what-if gives the next X (mode c: star r8c2 → r7c9 → r6c2 breaks the board; Boaz's own: star r6c9 → r5c2 → r4c10 → r10c3 → r7c1 breaks it, 4 steps), then mode a finishes with single cells. In the levels test. Empty board **d**: mode c stops after 27 steps with 9 stars (one what-if, r6c5); Boaz's position has 3 more stars, r2c1, r3c3, r5c4 (+ X r2c2, r3c4, r5c3), which he says he probably reached by chance (2026-11-28). So no logical path from the empty board is known yet; the missing step is in that stuck position (Boaz copied it into his app to check: same state).
Status: not in the guide. Mode d: one solution (0.01 s). Boaz's position (12 stars r1c4,9; r2c1,6; r3c3,8; r4c6; r5c4; r6c7; r7c5; r9c5,10; 66 X's): no mistakes. **Mode b from his position (no-test rules first): 4 steps, then stuck:** sure piece X r7c2 (row 8 = [r8c1-3] + [r8c7-8]; the pair holds at most 1, so [r8c1-3] must hold a star and r7c2 touches all of it — Boaz's rule), N-block X r6c1 (rows 4–5 lie in green and grey-blue, needing 1 each — Boaz's count), shape block X r5c1 (columns 2–3), pressured exclusion X r7c3 (purple; the only test star). (Old book order gave the same X's through test stars: exclusion r7c2, pressured r7c3, squeeze r5c1, r6c1.) Not yet classified. From the stuck point, a 3-step what-if (ch 13) works: a star on r8c2 → r7c9 (row 7) → r6c2 (row 6) fills column 2 and purple, so column 3 has no room → X r8c2; then mode b finishes (8 steps). No counting rule found yet (not searched).
Transcribed with `read_screenshot.py` (N=10, box x 44-1246, y 166-1441, border threshold 5); matches the by-eye reading cell for cell.
**Files:** `guide/sb/data/board7.json` (`grid`, `k`, `marks`: `*` star, `.` X, `_` open; `colors` sampled from the screenshot). `python3 solver_bt.py data/board7.json`.
Regions: A green (top left), B grey-green (r1c4-9), C grey-blue (big, right), D mauve (r2c6-8, r3c7-8), E rose (r3c3-5, r4-6c5, r7c5-8, r8c6), F purple, G tan (r6c7-9, r7c9), H teal (bottom left), I blue (r8c7-8, r9c8-10), J brown-mauve (r9c5-7, r10c7-10).
```
GRID = ["AAABBBBBBC","AAAAADDDCC","AAEEECDDCC","AAAAECCCCC","AAFFECCCCC",
        "AFFFECGGGC","HHHFEEEEGC","HHHFFEIICC","HFFFJJJIII","HHFFFFJJJJ"]
```
Solution (stars per row, 1-based columns): 1: 4,9 · 2: 1,6 · 3: 3,8 · 4: 1,6 · 5: 4,10 · 6: 2,7 · 7: 5,9 · 8: 3,7 · 9: 5,10 · 10: 2,8.

## Board 8 — 10×10, 2★ (saved 2026-11-28)
**Level:** empty board **a** (35 steps) and his position without the wrong X's **a** (20 steps), since the two mode a rules of 2026-11-28 (sure piece with any piece, counting with room). Before them: his position c, empty board d. Both in the levels test.
Status: **in the guide as Part 5 Puzzle 3** (2026-11-29, Advanced: needs most and least; 34 moves from the empty board, mode a, no test star; built with `puzzles/p8s.py`, Figures P3.1–P3.7). Also the example board of ch 3 sure part (Figures 3.5, 3.6) and ch 8.2.2 most and least (8.8, 8.9). Mode d: one solution (0.01 s). Boaz's position (4 stars r3c10, r4c6, r5c9, r6c7; 47 X's): stars all right, **3 wrong X's: r2c2 (his highlighted cell), r4c1 (both on mauve's stars), r5c3**. His position as it stands has no solution.
Transcribed with `read_screenshot.py` (N=10, box x 44-1246, y 138-1412, border threshold 5); matches the by-eye reading cell for cell. r2c2 shows tan because Boaz highlighted it.
**Files:** `guide/sb/data/board8.json` (`grid`, `k`, `marks`: `*` star, `.` X, `_` open; `colors` sampled).
Regions: A mauve (top left, r1-3c1-3, r4c1), B blue (r1-3c4, r4c2-4), C grey-green (big, top right), D small mauve (r3c10, r4c9-10, r5c9), E teal (left middle), F green (r4-6c6, r6c7), G purple (right), H slate (r6c2, r7c1-2, r8-9c1), I tan (middle bottom), J rose (bottom left).
Colors: A #91868c, B #7b85a0, C #889490, D #8f848c, E #81959e, F #819f93, G #898095, H #828999, I #9e977d, J #9b7b88.
```
GRID = ["AAABCCCCCC","AAABCCCCCC","AAABCCCCCD","ABBBEFCCDD","EEEEEFCCDG",
        "EHEIIFFGGG","HHEEIIGGGG","HJEEEIGIGG","HJJJJIIIGG","JJJJJJIIGG"]
```
Solution (stars per row, 1-based columns): 1: 4,10 · 2: 2,8 · 3: 4,10 · 4: 1,6 · 5: 3,9 · 6: 5,7 · 7: 2,9 · 8: 5,7 · 9: 1,3 · 10: 6,8.

## Board 9 — 10×10, 2★ (saved 2026-12-06)
**Level:** empty board **a** (35 steps: 13 sure part, 13 single, 6 forced, 2 counting (`nblock2`), 1 forced with pressure). In the levels test.
Status: not in the guide. **Generated, not one of Boaz's games:** `engine_k.generate(10, 2, random.Random(100))`, the first seed that mode a solves. Mode d: one solution. Boaz entered it on the Reddit r/starbattle puzzle maker (2026-12-06): "valid puzzle", rated **Hard**, hint-solvable, "51 steps, 12 strategies" (their scale not yet compared with our levels: need their strategy list and help page).
**Files:** `guide/sb/data/board9.json` (`grid`, `k`, `source`, `colors` from `render_k.color_map`).
Regions: A pink (big, top left), B light blue (top right), C green (left), D yellow (top middle), E purple, F orange (right), G teal (middle), H grey (bottom right), I red (bottom left), J periwinkle (bottom).
```
GRID = ["AAAAAADDDB","CAAAAADDBB","CCAAAAADBB","CCEAADDDDB","CEEEEGGDFB",
        "CEEEGGGGFF","CIIEEGGHFF","IIJJGGJHFH","IIIJJJJHHH","IIJJJJJJHH"]
```
Solution (stars per row, 1-based columns): 1: 4,10 · 2: 1,7 · 3: 5,9 · 4: 3,7 · 5: 1,9 · 6: 3,5 · 7: 8,10 · 8: 2,6 · 9: 4,8 · 10: 2,6.

## Board 11 — 10×10, 1★ (saved 2026-12-06)
**Level:** empty board **a**, basic rules only (14 steps: 10 single, 3 region in one line, 1 line in one region). In the levels test.
Status: not in the guide. **Generated:** `engine_k.generate(10, 1, random.Random(202))`, the first seed from 200 that mode a solves with basic rules only. Mode d: one solution. r/starbattle puzzle maker (2026-12-06): rated **Easy**.
**Files:** `guide/sb/data/board11.json` (`grid`, `k`, `source`, `colors` from `render_k.color_map`).
Regions: A pink (r1c2-3), B light blue, C green, D yellow (left), E purple (top right), F orange, G teal (right edge), H grey (r8-9c3), I red (bottom), J periwinkle (bottom left).
```
GRID = ["DAABBBBEEE","DDDBBCCEEE","DDDBBBCCEE","DDDBBBCEEE","DDDBCCCEEE",
        "DDDFFFFEEG","DFFFFFFEEG","JFHIIFIIIG","JJHIIFIGGG","JJJJIIIIIG"]
```
Solution (star per row, 1-based column): 1: 2 · 2: 5 · 3: 8 · 4: 1 · 5: 9 · 6: 6 · 7: 10 · 8: 3 · 9: 7 · 10: 4.

## Board 13 "Banbake" — 7×7, 1★ (saved 2026-12-07)
**Level:** empty board **b**: mode a stuck after 3 steps (the 3 sure parts), mode b solves it in 18 steps with 5 test-star steps (pressured exclusion 4, squeeze 1) plus frame block and leftover. In the levels test. **Site rating: Hard** (r/starbattle Star Battle Bot) — the first site board where Hard means test stars.
Status: not in the guide. From the site (screenshot 2026-12-07); Boaz's 3 X's on it (r2c2, r4c4, r6c5) are exactly mode a's 3 sure-part steps. Read with the screenshot reader (grid box given by hand) and checked by eye. Mode d: one solution.
**Files:** `guide/sb/data/board13.json`.
Regions: A pink (top), B green (top right), C teal (left and bottom), D blue (r2c3, r3c2-3), E purple (right and bottom), F mauve (r4c3, r5c3-4), G tan (r5c5-6, r6c6).
```
GRID = ["AAAAABB","CADAABE","CDDABBE","CCFAABE","CCFFGGE","CCCCEGE","CCCEEEE"]
```
Solution (star per row, 1-based column): 1: 1 · 2: 3 · 3: 5 · 4: 7 · 5: 4 · 6: 6 · 7: 2.

## Board 14 — 10×10, 2★ (saved 2026-12-08)
**Level:** empty board **a**, our named level **Tricky** at the top of the band (A = 9: 9 sure part; 30 steps: 15 single, 9 sure part, 5 forced, 1 line in one region). In the levels test. **Site rating: Tricky** (47 steps, 11 strategies) — matches; with Board 9 (A = 16, Hard, 51 steps, 12 strategies) and Puzzle 47 (A = 11, Hard) it puts the site's Tricky/Hard line between A = 9 and A = 11, where ours is (10).
Status: not in the guide. **Generated:** `gen_logic.py 10 2 --level tricky --seed 7`. Posted as "Sneaky Logic, Zero Coin Flips". Mode d: one solution. The site's copy matches ours cell for cell (checked from Boaz's screenshot).
**Files:** `guide/sb/data/board14.json` (`grid`, `k`, `source`, `colors`).
```
GRID = ["ABBBBCCEEE","AABCCCCCEE","AABDCCDCEE","FAFDDDDCEE","FFFFFDDDEE",
        "FFFFGDDDDE","FFFGGHHDDE","FJFGHHHDIE","FJFFFFHHIE","FJJJJJIIIE"]
```
Solution (stars per row, 1-based columns): 1: 1,4 · 2: 6,8 · 3: 1,3 · 4: 6,10 · 5: 3,8 · 6: 5,10 · 7: 2,7 · 8: 4,9 · 9: 2,7 · 10: 5,9.

## Board 15 — 10×10, 2★ (saved 2026-12-08)
**Level:** empty board **a**, A = 16 (all sure part; 39 steps: 16 sure part, 15 single, 5 forced, 2 region in one line, 1 line in one region), so our named level said **Hard**. In the levels test. **Site rating: Tricky** (told by Boaz, no screenshot of the site's copy) — the first board that breaks "A ≥ 10 = Hard": many sure parts alone stay Tricky. Hypothesis, **not concluded** (Boaz, 2026-12-08: keep collecting): Hard = needs counting **and** A ≥ 10; sure part alone, however many, = Tricky. It fits the 9 rated mode-a boards so far.
Status: not in the guide. **Generated:** `gen_logic.py 10 2 --level hard --seed 31`. Posted as "Brain Sweat, No Coin Tosses". Mode d: one solution.
**Files:** `guide/sb/data/board15.json` (`grid`, `k`, `source`, `colors`).
```
GRID = ["AAAACCCCDB","AEACCDDDDB","AEAACDDFDB","AEEECCDFBB","EEEEEEDFFF",
        "GEEEEHFFFF","GGEEEHFFFF","GEEEHHFFJF","GEIIHJFFJF","IIIIHJJJJJ"]
```
Solution (stars per row, 1-based columns): 1: 2,10 · 2: 5,8 · 3: 3,10 · 4: 5,7 · 5: 3,9 · 6: 1,6 · 7: 4,8 · 8: 1,6 · 9: 4,9 · 10: 2,7.

## Generated boards, not rated yet (saved 2026-12-30, from the 2026-12-06..08 session)
Made while building `gen_logic.py`; kept because the generator code has changed since, so the same seed may not give them again. Each file in `guide/sb/data/` holds `grid`, `k`, `source`, our `level` / `named_level` / `A` (`levels.py`, rule order of 2026-12-07), the `solution` (0-based) and `colors`. Mode d: one solution each. Named by date, not number.

### board_2026-12-06_10x10_1star — 10×10, 1★
**Ours:** Medium (mode a, A = 1). Source: engine_k.generate(10, 1, random.Random(100)), first board mode a solves (scratch script); called Board 10 in the chat; sent to Boaz, never rated.
**File:** `guide/sb/data/board_2026-12-06_10x10_1star.json`.
```
GRID = [
  "AAACCCCBBG",
  "ADAACCBBBG",
  "ADDDCCCEEG",
  "DDHDDCCEGG",
  "DDHHCCEEEG",
  "IDHHHFFGGG",
  "IIIHHHGGJJ",
  "IIHHJHHJJJ",
  "IJJJJJJJJJ",
  "JJJJJJJJJJ",
]
```
Solution (stars per row, 1-based columns): 1: 3 · 2: 7 · 3: 5 · 4: 2 · 5: 9 · 6: 6 · 7: 8 · 8: 4 · 9: 1 · 10: 10.

### board_2026-12-06_14x14_3star — 14×14, 3★
**Ours:** Easy (mode a, A = 0). Source: hill-climb scratch script (later gen_logic.py), seed 1, easy; called Board 12 in the chat; the site refused it (3-star).
**File:** `guide/sb/data/board_2026-12-06_14x14_3star.json`.
```
GRID = [
  "AAAAAAADDDBBBB",
  "CAAAADAADBBEBB",
  "CAAAADDDDDBEEB",
  "CAFAFFDGDDDGEE",
  "CFFFFGGGDGDGGE",
  "CFFFGGGGGGGGEE",
  "FFFGGGGGGHGEEI",
  "JFJGJGGGHHHEEI",
  "JFJGJGHHHHLIII",
  "JJJJJGKKHHLLLN",
  "JMKKKKKHHHLLNN",
  "MMMMKNKKHHHLNN",
  "MNNNKNHHHHLLLN",
  "MMNNNNNNNNNNNN",
]
```
Solution (stars per row, 1-based columns): 1: 5,11,13 · 2: 1,7,9 · 3: 5,11,13 · 4: 1,3,7 · 5: 5,9,14 · 6: 1,3,7 · 7: 10,12,14 · 8: 3,6,8 · 9: 10,12,14 · 10: 2,4,8 · 11: 6,10,12 · 12: 2,4,8 · 13: 6,11,13 · 14: 2,4,9.

### board_2026-12-07_10x10_2star_medium — 10×10, 2★
**Ours:** Medium (mode a, A = 1). Source: gen_logic.py 10 2 --level medium --seed 5 (2026-12-07 code); proposed to Boaz as the Medium test, not posted.
**File:** `guide/sb/data/board_2026-12-07_10x10_2star_medium.json`.
```
GRID = [
  "CCCCAFFBBB",
  "CCCCAFFBBD",
  "FFCAAFBBBD",
  "EFCFFFFBDD",
  "EFFFFFBBBB",
  "EEEJFFFFBG",
  "EJJJJFFGGG",
  "HJHHJFFFFG",
  "HHHJJFIIIG",
  "JJJJJJJIGG",
]
```
Solution (stars per row, 1-based columns): 1: 5,8 · 2: 2,10 · 3: 5,7 · 4: 3,9 · 5: 1,6 · 6: 3,10 · 7: 6,8 · 8: 1,4 · 9: 7,9 · 10: 2,4.

### board_2026-12-07_10x10_2star_hard — 10×10, 2★
**Ours:** Hard (mode a, A = 16). Source: gen_logic.py 10 2 --level hard --seed 5 (2026-12-07 code); not posted.
**File:** `guide/sb/data/board_2026-12-07_10x10_2star_hard.json`.
```
GRID = [
  "AAAAAADDDD",
  "BBAAAAADCC",
  "BBAEDDDDDC",
  "JBAEDEEEEC",
  "JEEEEEEEGC",
  "JFFFHEIEGC",
  "JFFFHEIIGG",
  "JJFHHEJIGG",
  "JJJHHJJIIG",
  "JJJJJJIIII",
]
```
Solution (stars per row, 1-based columns): 1: 4,6 · 2: 1,10 · 3: 6,8 · 4: 2,10 · 5: 4,7 · 6: 2,9 · 7: 5,7 · 8: 3,9 · 9: 1,5 · 10: 3,8.

### board_2026-12-08_10x10_2star_tricky — 10×10, 2★
**Ours:** Tricky (mode a, A = 9). Source: gen_logic.py 10 2 --level tricky --seed 21 (2026-12-08 code); not posted.
**File:** `guide/sb/data/board_2026-12-08_10x10_2star_tricky.json`.
```
GRID = [
  "EAAABBBBBB",
  "EEEEBBBBCC",
  "EEEDDDDBCC",
  "EEEFDFBBBC",
  "GGEFFFFFCC",
  "GGGFFFFHCC",
  "GGGGIIFHHH",
  "JJGJIIIIHH",
  "JGGJJIJJHJ",
  "JJJJJJJJJJ",
]
```
Solution (stars per row, 1-based columns): 1: 2,4 · 2: 8,10 · 3: 4,6 · 4: 1,8 · 5: 3,10 · 6: 5,7 · 7: 2,9 · 8: 5,7 · 9: 3,9 · 10: 1,6.

## Next boards
Add each new board here: size, k, date, grid, region names and colors, whether Boaz's X's were all correct, and its status in the guide.
