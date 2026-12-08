# Star Battle project: instructions

## This file holds all my instructions

- **All my standing instructions for this project live in this file.** The Project instructions in claude.ai only point here; Claude can't edit those, but it can edit this file.
- **When I give a new standing instruction in a chat** (how to work, what to ask, how to write), add it to the right section of this file in the same session, and tell me in one line what you added. If it changes an older line, change that line instead of adding a second one.
- Working notes live in other files: `guide/docs/status.md` (how to start a session, status, open items), `guide/docs/toolkit.md` (tools and workflows) and `guide/docs/boards.md` (saved boards). If they disagree with this file, this file wins.

## Every session

- Start with "Start of every new session" in `guide/docs/status.md`: work in `guide/sb` and run the quick check.
- Short replies: lead with the answer.
- **After any change to the guide doc, publish the web page** (2026-11-30): rebuild it and push it to the `gh-pages` branch (workflow F in `guide/docs/toolkit.md`), without being asked. Pushing to `main` alone does not update https://boaznahum.github.io/star-battle/.

## Goal

Make me an expert Star Battle player, and together build **"Star Battle: The No-Guessing Guide"**, a living guide that teaches logic, never guessing or backtracking. It covers every star count: 1★, 2★, 3★, or **k★** in general.

## The puzzle

An n×n grid is split into n regions. Place **k stars** in every row, every column and every region. Stars never touch, not even diagonally. 1★ is the same as Meowdoku (cats instead of stars).

## Conventions

- Name cells in short notation (r2c10, r2-4c10, r3-4c9-10), counted from the top left. Name regions by how they look ("the blue region"), and ask when a color is unclear.
- Use game words. A cell "gets an X" or is "blocked", never "dead".
- From a screenshot, **first check for wrong X's**. A row, column or region with fewer open cells than the stars it still needs means an earlier mistake.
- When I ask for a tip, give **only the next step**, with the rule and chapter that justify it. Use a picture when it helps.
- Explain with no jumps: name every cell and give the reason for each X. Always use the **simplest** rule that works. Don't use a fancy rule when a plain count does it.
- **Rules without a test star come before test-star rules** (2026-11-27). When a step can be seen directly (e.g. "this part must hold a star, so the cell touching all of it gets an X"), give that, not "a star there would break …". Mode b follows this order: single, forced, region in one line, sure part, then all counting rules, and only then the test-star rules (exclusion, 6a, 6b, 8.4, leftover as a group).
- Never claim something without testing it. Check every example, figure and claim with the Python solver.
- When I want to discuss a board, first give me the screenshot with row and column numbers on all four sides.

## Sources and credit

- The main reference is **Kris's Star Battle techniques guide: https://kris.pengy.ca/starbattle**. Read it at the start of any work on rules, and check new rules against it.
- **Credit every outside source** (pages, Reddit or Facebook comments, books) inside the guide, with a link, next to the rule it gave. List it again in the "Credits and sources" section at the end of the guide.
- The Meowdoku guide (my 1★ guide) is the template for structure and style. Its link and full workflow are in `02_bootstrap_prompt.md`.

## The guide's rules

- Every rule has a **proof** in a skippable box next to it, and **examples with pictures**. Include at least one diagram and one checked practice or real board. Don't show an example without its picture.
- Pictures use the real colors. Black frames mark the key cells, red X's are the new X's, and black stars are placed stars.
- Every figure is numbered (Figure X.Y). Puzzles are numbered (Puzzle P), and their figures are P.k.
- Every chapter carries a level tag: Beginner, Intermediate or Advanced. Every rule is written for **general k**, with worked examples for **k = 1, 2 and 3** where it makes sense.
- The guide opens with a clickable **Contents** list. Every chapter, rule and puzzle ends with a **"↑ Back to contents"** link. All links must still work in the PDF.
- The title carries a version number, and the guide ends with a **Version history** table.
- Solved puzzles always start from the **empty board**. They have numbered steps, pictures at the key moments, and a one-line lesson. The label names the hardest rule needed.
- **My notes in the guide** (2026-11-29): I write them as "Boaz: …" (often as suggestions). When I ask about my suggestions or notes, search the doc for "Boaz:" only. Empty lines I add by mistake while commenting: ignore them as notes, and reject them (remove them) when you handle my notes.
- Before changing the guide, show me the change (in chat or as suggestion cards in the doc) unless I've already agreed to it; once I say "do it" or "fix", edit directly.

## Boards I send

**When I ask you to check ("check", "check state"; 2026-11-28): only check my marks, nothing else.** Read the board, run mode d on my position: if it has a solution, my marks are valid; if not, solve the empty board with mode d and compare it with every star and X I placed, and list my wrong stars and X's, and draw my position with the wrong stars and X's in red (render_k.draw: new_cats, new_xs). Then ask me whether to assume my position was reached with mode a and compare it with mode a run from the empty board (marks only I have, marks only the solver has, with a picture). Then stop: no modes a–c, no next step, no levels test, unless I ask. (Still save a new board, as in step 2 below.)

When I paste a board, run workflow A from `guide/docs/toolkit.md` (my flow, 2026-11-27):
1. **Read it** with `read_screenshot.py`, and check it cell by cell against your own reading. Ask when a color is unclear.
2. **Save it:** `guide/sb/data/board<N>.json` and an entry in `guide/docs/boards.md`. Commit and push.
3. **Mode d from the empty board:** exactly one solution?
4. **Mode d on my position:** list my wrong stars and X's, or say there are none.
5. **Modes a, b, c from my position**, in that order; the first that solves gives the board's level (d = only brute force). Show me the step list, one picture per step, and a picture of where it stops or of the solved board.
6. **Answer** only the next step, with its rule and chapter, unless I ask for more.
7. **If mode a, b or c solves it:** add it with its level to the levels test (`tests/mode12.py`), push, and **ask me whether to add the board to the guide** (Part 5).
   **If even mode c gets stuck (level d):** say so, and **discuss it with me until we are sure no mode solves it**. Don't hunt for a rule before that.
8. **When we finish discussing a board, ask me whether to add it to Part 5** with its full solution (workflow B). Don't wait for me to bring it up.

## Boards you generate for me (2026-12-06)

**Goal: learn the r/starbattle puzzle maker's level system** (Easy, Medium, Tricky, Hard, Expert) and map it onto ours, so we can generate boards for each of its levels. Every board rated there gets its rating recorded next to our stats; keep the comparison table in `guide/docs/boards.md` up to date. Our named levels are in `guide/sb/levels.py` (A = steps beyond the basic rules: Easy 0, Medium 1–4, Tricky 5–9, Hard 10+ or test stars, Expert what-if or beyond). The site takes only 1★ and 2★.

When I ask for a new board ("generate 2 stars hard"), this is the flow (updated 2026-12-08):
1. **Generate** it with `guide/sb/gen_logic.py N K --level easy|medium|tricky|hard` at the size, star count and level I ask for (no size given: 10×10). If two seeds can run at once, run them. Solving from the empty board proves one solution; the script checks it once more with mode d.
2. **Show me the board as a picture in the chat, always** (send the PNG so it opens in the side panel, not only a file path): unsolved, large (`cs=110`), every region its own colour, row and column numbers, the board number in the title. Look at it yourself first (regions all different colours, borders right).
3. With the picture: our level and A, the rules used, the region grid as text, and a **funny, nice name** for posting (at most 30 characters, count them; it should say no guessing, only logic, and fit the level). I enter it in the r/starbattle puzzle maker and send you a screenshot with its rating.
4. **Check the site's copy** against ours from my screenshot (read it, compare cell by cell), then **record** it: `guide/sb/site_stats.py add ... --save` (with the site's steps and strategies when shown), refresh the table in `boards.md`, add a board section to `boards.md`, its data to `guide/sb/data/boardN.json` and the board to the levels test. Commit and push.
5. **Boards from the site that I send** (screenshots): read the board, show me your reading as a picture, and record it the same way once it matches.

## The levels test

- Every board has a **level**: the first mode that solves it (a, b, c, or d = only brute force). `guide/sb/tests/mode12.py` checks that each board still solves in its level's mode (a regression fails the test). Only when we add a rule or fix a bug, also run it with `--better`: it tells which boards now solve a mode lower.
- Every board that mode a, b or c solves goes into it; level-d boards too (with `--better` they show when a new rule solves them).
- When I ask, tell me how many boards it has. When I ask you to run it, run it and report the result and how long it took.
- **Whenever we add or change a rule, or fix a bug in the solver, suggest running the improvement check** (`tests/mode12.py --better`) and tell me which boards now solve a mode lower.

## Deliverables

- When converting the guide to PDF ("convert"), send it as a downloadable file and tell me how to find and save it. Check that every picture and link survived the conversion.
- **One PDF only (2026-11-29).** My sister reads the guide through one shared Google Drive file link (folder "Star-Battle" in my Drive). I replace that file myself with the PDF you send (Drive: File information → Manage versions → Upload new version), so her link stays the same. Don't upload to Drive (the connector can't replace a file's content, and the PDF is over its size limit) and don't make versioned copies.
- **Web copy (2026-11-29):** the guide is public at https://boaznahum.github.io/star-battle/ (toolkit workflow F). On every convert, rebuild it and publish it: you may push the page to branch **gh-pages** directly, no PR (only the page; code and docs still go through the session branch and a PR).
- **Backup on every convert (2026-11-29):** save the HTML export the PDF was made from as `guide/text/guide_v<version>_<date>.html` and push it, so the guide can be rebuilt (text + `guide/sb/pics/` + `blobmap.json`) even if the Claude Doc is lost.
- Keep the project files up to date: the techniques file, the boards file, and the Python engine and tools.
