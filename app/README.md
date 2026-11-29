# Star Battle application

Boaz's own Star Battle solver, to be built here as a proper Python package (`app/starbattle/`, tests in `app/tests/`).

Starting points in `guide/sb`:
- `solver_bt.py`: mode 1, a fast bitmask backtracking solver (the reference for correctness).
- `engine_k.py`: the guide's rules as code (Board, State, every rule, `find_step`, board generator).
- `mode2.py`: rules-only solving with a step report.
- `guide/sb/data/` and `guide/docs/boards.md`: boards to test against.

Keep `guide/` as the book's toolkit. Copy or port code into `app/` instead of importing from `guide/sb`, so the app doesn't depend on the guide's scripts.
