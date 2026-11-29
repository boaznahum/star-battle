# Meowdoku real boards (for the guide)

Saved boards from Boaz's real games. Transcription: one letter per color, rows top to bottom. X = Boaz's X's at the time of the screenshot (row, col, 1-based). Verify with `claude/meowdoku_engine.py` (Board(grid).count_solutions(), find_step()).

## Puzzle 1 — 8×8, frame block (saved 2026-11-21)
Status: in the guide as chapter 11's real example and as Part 5 Puzzle 1 (solved from the EMPTY board, 12 steps: 1 frame block, 2 teal vertical pair shapes, 3 pink extended kill-all, 4 yellow diagonal pair, 5–12 forced cats).
Rule for Part 5: always solve from the clean, empty board, never from Boaz's partly played screenshot; never say "the board as I had it".

## Part 5 format (agreed 2026-11-21)
Start picture + "Try it yourself first" → numbered steps → pictures only at key moments, several steps per picture: red X's and black cats carry their step number in a badge, light grey X's = cells blocked by the numbered cats, dark grey X's = already on the board → numbered list under each picture → solved board → one-line lesson. Renderer: draw(..., numbered=[((r,c), n, 'x'|'cat')], light_xs=[...]). Difficulty label = the hardest rule needed, matching the chapter level tags, e.g. "Advanced: needs the frame block".
Other decisions (2026-11-21): the squeeze stays in ch 6b (ch 8 notes that for 2 rows the squeeze finds the same X's); the title carries a version number ("Version 0.1"), with a Version history table at the end of the guide.

Colors: P light pink, B light blue, N brown, V purple, T teal, Y yellow, G green, D dark pink.
Game-like hex used in pictures: P #efb8d0, B #83b9e2, N #a6734f, V #977ed1, T #6ab4b3, Y #debd62, G #b7d89b, D #de8cb5.

```
GRID = ["PPPBBBBB",
        "PNNNNNVB",
        "PTNNNVVB",
        "TTYYNVVB",
        "TYYNNVVG",
        "DYNNNVVG",
        "DNNNNNVG",
        "DDDDDDGG"]
X = {2: [2], 3: [1], 4: [2], 5: [2]}
```
Checked: one solution, columns by row = [3, 8, 2, 4, 6, 1, 5, 7]. All four X's are correct.
Frame block: rows 1, 8 + columns 1, 8 hold light pink, light blue, dark pink, green fully → X on r1c1, r1c8, r8c1, r8c8, r4c1, r5c1 (teal) → teal's cat on r3c2.
The logic solve from this position finishes in 29 steps without either-or.

## Batch 1 — 20 screenshots (2026-11-21), read by sub-agents
Legend: P light pink, D dark pink, R red, O orange, Y yellow, G green, T teal, B light blue, S grey-blue, N navy, V purple, W brown. All unique, all solve by logic from empty. Status: in the guide (solved): Puzzle 2 = IMG_4268, Puzzle 3 = IMG_4273, Puzzle 4 = IMG_4269, Puzzle 5 = IMG_4271, Puzzle 6 = IMG_4266, Puzzle 7 = IMG_4275, Puzzle 8 = IMG_4210, Puzzle 9 = IMG_4270, Puzzle 10 = IMG_4213, Puzzle 11 = IMG_4274, Puzzle 12 = IMG_4267, Puzzle 13 = IMG_4253, Puzzle 14 = IMG_4251, Puzzle 15 = IMG_4208, Beginner Puzzles 16–21 = IMG_4212, 4214, 4211, 4215, 4209, 4272. All 20 boards of batch 1 are in the book. Levels (2026-11-21): squeeze and N-block are Intermediate; Part 5 renamed 'Real puzzles' with a level index. Build puzzles with claude/meowdoku_puzzle_build.py. IMG_4253/4251 are guide pictures (Fig 6.1, 9.1). Too easy (quick rules only): 4215, 4214, 4212, 4211, 4209, 4208, 4272.

- IMG_4275 (11x11, needs: squeeze, 70 steps): TTPPPPPPPYY / TTPPPPOPPYY / TTPPDPOPPYY / VTDDDOOOOYY / VTDOOOBBRYY / VTDDOOBRRRY / VTTDBBBNNNN / VTTDBBBBBNN / VVWDDDDDDDD / GGWWWDWWWWW / GGWWWWWWWWW
- IMG_4274 (10x10, needs: squeeze, 62 steps): GWWPPPPPPP / GGWPPTOPPP / VVWPWTOPPP / VVWWWTOOPP / VVWNNTTOOO / VVWNNNNNOO / VVWNWNNBOB / VVWNWYRBBB / VVWWWYRRBB / VVWWWYRRRR
- IMG_4273 (10x10, needs: squeeze, nblock1, 35 steps): PPPPPVVVVV / TPTTPPPPPV / TTTTTTVVVV / GGGTWWYYWB / GGTTDWWWWB / TGTODDDDBB / TTTOOOODDB / TSSOOOODBB / TSSOOOODBB / TSSSSOODBB
- IMG_4272 (10x10, needs: quick rules only, 36 steps): BBBBBBBBBG / PBNNNBBBBG / TNNNNNNNBD / TNSSSNDDDD / TNNNSSDYYD / TTONNSSSYD / TTOONSYSYY / TTTOOSYSYY / TTTOVSYSYY / TTTVVYYYYY
- IMG_4271 (10x10, needs: squeeze, nblock1, 54 steps): TTGGGGGTTT / PTGGGTTTTT / PTTTTTOTTT / PTVVVOOOTT / PTWVVVDOOO / PTWWWDDOBB / PTSSWDDBBB / PTSSTTTBBB / PTTSTYTTTT / PPTTTYYYYT
- IMG_4270 (10x10, needs: squeeze, 29 steps): TPNNNNGGNN / TPNDDNNNNN / TTTTDDDDDN / TDDDDRDDNN / TRDRRRDNNN / TRDDDRDDON / RRRDRRSOON / YYRRRROORR / VYYYYRRRRR / VVVVVVVVRR
- IMG_4269 (10x10, needs: squeeze, nblock2, 47 steps): WWWWWWWWGN / WWDWSWWGGN / WDDDSSWNNN / WWDDDSSSON / DDDODOOOON / DDOODONNNN / DYYODONNPP / DDYOOONTTP / DVYOOTTTTP / DOOOOOTPPP
- IMG_4268 (8x8, needs: squeeze, 23 steps): YYYYBGGG / YNYBBGGG / PNNNBGGG / NNNBBBGG / SOOOBBGV / SOOOOBVV / SOSSOVVV / SSSSVVVV
- IMG_4267 (10x10, needs: squeeze, 75 steps): RRRRRRRRYY / RORVVVRRRY / OORVGGGRRY / OOVVVVBBRY / OBBBBBBBBY / OOODBDDBYY / ODDDBDDBBY / OTTDDDDDBY / OOTNDDNYYY / PPPNNNNNNY
- IMG_4266 (10x10, needs: squeeze, nblock1, 62 steps): PPPPPTTTTT / PPPTTTTTTT / PPPODDTTTT / PPPOVDDDDT / PPBOVVYYYR / BPBOOVVYRR / BBBBOVVRRR / BGGGOSSSSR / GGGGOOOSSS / GGOOOOOOOS
- IMG_4253 (10x10, needs: squeeze, 46 steps): YYYRRRVVVG / YYYRRRVVVV / YBYRBRRRRV / YBYBBBNNVV / BBBBNNNOOO / BNNNNOOOTO / BBBNNOOTTO / BDBDOOOTTT / DDDDDDTTTT / DDDDDTTTPP
- IMG_4251 (10x10, needs: squeeze, 60 steps): TVGGGGGRRR / TVVVVVGGGR / TTTTRRGRRR / TDDDNRGGGR / TTDNNRGRRR / TDDSNRRRNR / TDWWNNNNNR / TDYWWWWWNN / TTYYYTPWWN / TTTTTTPWNN
- IMG_4215 (10x10, needs: quick rules only, 19 steps, level 853): OOOOOONGGG / OODDDBNNGG / OOODBBBNGG / ODDDBNNNNN / DDVDBNDNSS / DDVDDDDNNS / DDVDDWWWNS / VVVVVVVWWS / YVVVVVWWWW / YVWWWWWWWP
- IMG_4214 (8x8, needs: quick rules only, 28 steps): SSSSSSNN / SSSVYNNN / SSGVYYNN / SGGVYYYN / SOOOTTTN / SPOOTTNN / PPPOTNNP / PPPPPPPP
- IMG_4213 (10x10, needs: squeeze, 41 steps, level 830): VVVVVVRRGR / VVRRRRRRRR / VRRBBONRRR / VRRBOONRRR / VYVDONNRRN / VYVDOONRRN / VVVDDNNNNN / VDVVDNNNNN / DDDDDDSNNN / DDDDDSSNPP
- IMG_4212 (8x8, needs: quick rules only, 23 steps): VVVVYTTT / RRRVYYYT / GNRVYSST / GNRVSSST / GNRRSNNT / GNRRSSNP / GNNNNSNP / GGGGNNNP
- IMG_4211 (9x9, needs: quick rules only, 24 steps, level 827): PPPPPPPPP / TTTTTTPPP / TTTTGTTPP / BBOTGGTTP / OOOTTTTTT / OOOTYYTTS / TTTTYTTVS / TTTTTTVVV / RRRRRRRRR
- IMG_4210 (11x11, needs: squeeze, 70 steps, level 825): PPPPYYYNNNN / TTPPYNNNNNN / TTWWWNNNNSS / TTWRRNNNSSS / TRRRRRRNSSG / TTRRORRSSGG / TDDOOOOSSGG / DDDDDOSSGGG / DDDDVVVGGGG / DDDVVVVGGGG / DDDDVVVVGGG
- IMG_4209 (10x10, needs: quick rules only, 28 steps): TTTTTTTPPP / TTTTTTPPPP / TTTDTNPPPP / YYYDDNNRRR / YYVVDNORRR / YYVVDOOORR / YVVGDSSRRD / VVVGDSRRDD / GGGGDSRRDD / GGGGDDDDDD
- IMG_4208 (9x9, needs: quick rules only, 57 steps, level 824): RRRRRRRRR / RRRRRRRRV / RRPRRRRRV / PPPROOOOV / BBBROOTVV / GGBROOTVY / GBBRODTVY / GGBRODTVY / BBBDDDTYY


## Puzzle 22 (2026-11-22), 10×10, the hardest so far
Grid: PPPPPPPBBB / PPPPPBPBBB / PPWWWBBBBB / TTDDWBBGGG / TTDDWBBVVV / TTTDWWYYVY / TTTDNWWYYY / ODDDNNWYYY / OONNNWWYYY / ONNNWWWYYY. Every book rule stalls after step 10. Step 11 is a 2-step what-if (a cat on row 2, column 6 would force yellow onto row 6, column 7 and leave column 9 empty). Step 12 is the crossing count (new ch 11a), which is also the N-block on columns 8–10. Puzzle builder: puzzle_build.py now has whatif() as a fallback. The doc has a clickable Contents list; links are [text](#<heading block id>).
