"""Levels test: every board in data/mode12_boards.json has a level, the first mode that solves it:
  a  rules without a test star                 mode2.run_mode(..., 'a')
  b  plus the one-look test-star rules         mode2.run_mode(..., 'b')
  c  plus a what-if of at most 3 steps         mode2.run_mode(..., 'c')
  d  brute force only (solver_bt); no logic mode finishes it
Each board: the stored solution is checked (solver_bt.BT.check; --full also re-checks it is the only one, slow on
15x15), then the board is run at its level (it must solve: else REGRESSION) and one level lower (if that solves
too: BETTER, update the level). Every mode-2 step is checked against the solution.
Usage: python3 tests/mode12.py [--full]"""
import sys, json, time; import _sb
from solver_bt import BT
import mode2
ORDER = ['a', 'b', 'c', 'd']
full = '--full' in sys.argv
better_check = '--better' in sys.argv
boards = json.load(open(_sb.DATA + '/mode12_boards.json'))['boards']
print(f"{len(boards)} boards in the levels test: " + ', '.join(f"{sum(b['level'] == L for b in boards)} at level {L}" for L in ORDER))
t_all = time.time(); fails = better = 0
def run(b, L, sol):
    t = time.time()
    r = mode2.run(b['grid'], b['k'], solution=sol, placed=[tuple(x) for x in b.get('stars', [])],
                  xs=[tuple(x) for x in b.get('xs', [])], log=None, **mode2.MODES[L])
    return r, time.time() - t
for b in boards:
    t0 = time.time(); sol = {tuple(x) for x in b['solution']}; bt = BT(b['grid'], b['k'])
    ok = bt.check(sol) and (not full or bt.solve()['status'] == 'unique')
    L = b['level']; note = ''
    if not ok:
        res = 'FAIL'; note = 'stored solution is wrong'
    elif L == 'd':
        res = 'PASS'; note = 'solution checked'
        if better_check:
            r, dt = run(b, 'c', sol)
            if r['status'] == 'solved': res = 'BETTER'
            note = f"mode c {r['status']} ({dt:.1f}s)"
    else:
        r, dt = run(b, L, sol)
        if r['status'] != 'solved':
            res = 'REGRESSION'; note = f"mode {L} {r['status']} after {len(r['steps'])} steps"
        else:
            res = 'PASS'; note = f"mode {L} solved, {len(r['steps'])} steps ({dt:.1f}s)"
            lower = ORDER[ORDER.index(L) - 1] if L != 'a' else None
            if lower and better_check:
                r2, dt2 = run(b, lower, sol)
                note += f"; mode {lower} {r2['status']} ({dt2:.1f}s)"
                if r2['status'] == 'solved': res = 'BETTER'
    fails += res in ('FAIL', 'REGRESSION'); better += res == 'BETTER'
    print(f"{res:10s} level {L:3s} {b['name']:40s} {note}   [{time.time() - t0:.1f}s]")
print(f"{len(boards) - fails} pass / {fails} fail" + (f" ({better} better: update their level)" if better_check else '') + f"   total {time.time() - t_all:.1f}s")
sys.exit(1 if fails else 0)
