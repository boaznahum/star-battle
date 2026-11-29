# Star Battle starter kit (from the Meowdoku project, 1★)

Python tools to port to k★ (see 02_bootstrap_prompt.md, section 5):
- engine.py: Board, State, find_step (all 1★ book rules), either_or, count_solutions, generate_fast
- finned.py, cross.py, revleft.py: extra 1★ rules (finned N-block, crossing count, leftover in reverse)
- meowdoku_solver.py: older checker (squeeze)
- render.py: board pictures (draw, draw_fragment)
- puzzle_build.py: step-by-step solved-puzzle builder (pictures + step text)
- make_pdf.py: full PDF from the Claude Docs HTML export + local pictures (the built-in export keeps only 32 pictures)
- meowdoku-boards.md: 22 real 1★ boards (regression tests for the k=1 engine)
- meowdoku-pdf-howto.md: PDF conversion steps

The tools import each other from one folder: unzip everything into one working folder.
Some files use a fixed path (/home/claude/meow) in sys.path.insert. Change it to your folder.
