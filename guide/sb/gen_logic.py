"""Generate a Star Battle board that a logic level solves from the empty board (Boaz's flow, 2026-12-06).

How: a random solution S and random regions around it (engine_k), then hill climbing: move one cell that is
not in S to a neighbouring region (S stays a solution, regions stay connected), run the solver, keep the move
if it gets at least as far (score = 3 x stars placed + cells decided), undo it otherwise. Restart with a new
S after 800 moves without progress. Stop when the solver finishes: every step is a sound rule, so solving from
the empty board proves the board has exactly one solution (mode d is run once more as a check).

Levels (levels.py, fitted to the r/starbattle ratings 2026-12-07):
  easy    only the basic rules: single, forced, region in one line, line in one region
  medium  mode a with 1-4 steps beyond the basic rules (A)
  tricky  mode a, A = 5-9
  hard    mode a, A >= 10 (Hard by test stars is not generated yet)
  a       any board mode a solves
For medium the climb uses the basic rules, for tricky and hard the basic rules + sure part; mode a is run each
time the climb gets further, and the board is kept when mode a solves it at the target level (generate_logic).

Usage (from guide/sb):
  python3 gen_logic.py N K [--level easy|a] [--seed S] [--seconds T] [--name NAME]
  e.g. python3 gen_logic.py 14 3 --level easy --seed 1     (about 2.5 min; 10x10 2-star takes about 1 s)
Prints the grid and the rules used; draws the unsolved board to out/gen/<NAME>.png, every region its own
colour (out/gen/<NAME>.json holds grid, k, level, seed, colours).
"""
import _sb
import argparse, json, os, random, sys, time
from collections import Counter
from engine_k import Board, State, find_step, apply, random_solution, grow_regions, _connected, rule_surepiece
from mode2 import run_mode
from levels import advanced_steps, name_for, NAMES
import solver_bt

BASIC = {'single', 'forced', 'inline'}   # 'inline' = region in one line + line in one region
COLORS = ["#f6a5c0", "#8fc7f0", "#b5e3a1", "#ffd77a", "#c9b3f2", "#ffb38a", "#9ee0d6", "#e6e6e6",
          "#f2a3a3", "#a8b8e8", "#dbe89a", "#e0b48c", "#d9a0d9", "#7fd1b0", "#f0c8a0", "#b0d0e8"]


def solve(grid, k, level):
    """Run the level's solver from the empty board -> (status, state, steps)."""
    if level not in ('easy', 'sure'):
        r = run_mode(grid, k, 'a', log=None)
        return r['status'], r['state'], r['steps']
    b = Board(grid, k); st = State(b); steps = []
    while len(st.placed) < b.n * k:
        if st.broken(): return 'wrong', st, steps
        s = find_step(st, only=BASIC) or (rule_surepiece(st) if level == 'sure' else None)
        if s is None: return 'stuck', st, steps
        steps.append((st.copy(), s)); apply(st, s)
    return 'solved', st, steps


def _move(g, n, S, rng):
    """Move one random non-S cell to a neighbouring region, keeping its old region connected."""
    for _ in range(200):
        r, c = rng.randrange(n), rng.randrange(n)
        if (r, c) in S: continue
        old = g[r][c]
        nbs = [g[r + dr][c + dc] for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
               if 0 <= r + dr < n and 0 <= c + dc < n and g[r + dr][c + dc] != old]
        if not nbs: continue
        g[r][c] = rng.choice(nbs)
        if _connected(g, old, n): return r, c, old
        g[r][c] = old
    return None


def generate_logic(n, k, rng, level='easy', seconds=600, patience=800, log=None):
    """Board (list of strings) of the given level, or None after `seconds`. Returns (grid, steps).
    easy / a: climb with that level's solver until it finishes.
    medium / tricky / hard: climb with the fast basic solver (tricky, hard: basic + sure part); each time it gets further than before (and past a
    tenth of the stars), test the board with mode a; return it when mode a solves it at the target level. Once
    mode a solves it at an easier level, start a new board (more climbing only makes it easier)."""
    t0 = time.time(); named = level not in ('easy', 'a')
    climb = {'medium': 'easy', 'tricky': 'sure', 'hard': 'sure'}.get(level, level)
    score = lambda st: 3 * len(st.placed) + (n * n - len(st.cand))
    order = [x.lower() for x in NAMES]
    while time.time() - t0 < seconds:
        S = random_solution(n, k, rng)
        if not S: continue
        g = grow_regions(n, k, set(S), rng)
        if not g: continue
        S = set(S); g = [list(r) for r in g]
        status, st, steps = solve(["".join(r) for r in g], k, climb)
        cur, best, flat, it = score(st), -1, 0, 0
        while flat <= patience and time.time() - t0 < seconds:
            if named and status != 'wrong' and cur > best and len(st.placed) * 10 >= n * k:
                best = cur
                ra = run_mode(["".join(r) for r in g], k, 'a', log=None)
                if ra['status'] == 'solved':
                    got = name_for('a', advanced_steps(ra['steps'])).lower()
                    if got == level: return ["".join(r) for r in g], ra['steps']
                    if log: log(f"mode a solves it, but {got} (A = {advanced_steps(ra['steps'])})")
                    if order.index(got) < order.index(level): break
            if status == 'solved':
                if not named: return ["".join(r) for r in g], steps
                break
            mv = _move(g, n, S, rng)
            if not mv: break
            status, st, steps = solve(["".join(r) for r in g], k, climb); sc = score(st); it += 1
            if status != 'wrong' and sc >= cur:
                flat = flat + 1 if sc == cur else 0; cur = sc
            else:
                r, c, old = mv; g[r][c] = old; flat += 1
                status, st, steps = solve(["".join(r) for r in g], k, climb)
            if log and it % 200 == 0: log(f"move {it}: placed {len(st.placed)}/{n * k} ({time.time() - t0:.0f}s)")
    return None


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('n', type=int); ap.add_argument('k', type=int)
    ap.add_argument('--level', choices=['easy', 'medium', 'tricky', 'hard', 'a'], default='easy')
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--seconds', type=int, default=600)
    ap.add_argument('--name', default=None)
    a = ap.parse_args()
    t0 = time.time()
    res = generate_logic(a.n, a.k, random.Random(a.seed), a.level, a.seconds, log=print)
    if not res: sys.exit(f'none found in {a.seconds}s')
    grid, steps = res
    assert solver_bt.solve(grid, a.k, max_seconds=120)['status'] == 'unique'
    tech = Counter(s[1]['tech'] for s in steps)
    print(f"{name_for('a', advanced_steps(steps))} (A = {advanced_steps(steps)}): solved by level {a.level} in {len(steps)} steps ({time.time() - t0:.0f}s): {dict(tech)}; mode d: unique")
    print(json.dumps(grid))
    from render_k import draw
    name = a.name or f"gen_{a.n}x{a.n}_{a.k}star_{a.level}_s{a.seed}"
    regs = sorted(set("".join(grid)))
    cols = {R: COLORS[i % len(COLORS)] for i, R in enumerate(regs)}
    os.makedirs(os.path.join(_sb.OUT, 'gen'), exist_ok=True)
    draw(grid, os.path.join(_sb.OUT, 'gen', name + '.png'), title=f"{a.n}×{a.n}, {a.k}★", cs=80, colors=cols)
    json.dump(dict(grid=grid, k=a.k, level=a.level, seed=a.seed, colors=cols),
              open(os.path.join(_sb.OUT, 'gen', name + '.json'), 'w'), indent=1)
    print('picture:', os.path.join('out', 'gen', name + '.png'))
