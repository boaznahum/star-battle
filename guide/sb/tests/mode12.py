"""Levels test (mode 1-2 test): every board in data/mode12_boards.json is solved at its level, the smallest mode
that solves it:
  1.5  mode 2 without tests (rules without a test star)      mode2.run(..., tests=False)
  2    mode 2 (plus the test-star rules)                       mode2.run(...)
  3    mode 3 (plus the last resort: what-if, at most 3 steps)  mode2.run(..., whatif=3)
  1    mode 1 only (no rules finish it)
Each board: the stored solution is checked (solver_bt.BT.check; --full also re-checks it is the only one, slow on
15x15), then the board is run at its level (it must solve: else REGRESSION) and one level lower (if that solves
too: BETTER, update the level). Every mode-2 step is checked against the solution.
Usage: python3 tests/mode12.py [--full]"""
import sys, json, time; import _sb
from solver_bt import BT
import mode2
ORDER = ['1.5', '2', '3', '1']
RUN = {'1.5': dict(tests=False), '2': {}, '3': dict(whatif=3)}
full = '--full' in sys.argv
boards = json.load(open(_sb.DATA + '/mode12_boards.json'))['boards']
print(f"{len(boards)} boards in the levels test: " + ', '.join(f"{sum(b['level'] == L for b in boards)} at level {L}" for L in ORDER))
t_all = time.time(); fails = better = 0
def run(b, L, sol):
    t = time.time()
    r = mode2.run(b['grid'], b['k'], solution=sol, placed=[tuple(x) for x in b.get('stars', [])],
                  xs=[tuple(x) for x in b.get('xs', [])], log=None, **RUN[L])
    return r, time.time() - t
for b in boards:
    t0 = time.time(); sol = {tuple(x) for x in b['solution']}; bt = BT(b['grid'], b['k'])
    ok = bt.check(sol) and (not full or bt.solve()['status'] == 'unique')
    L = b['level']; note = ''
    if not ok:
        res = 'FAIL'; note = 'stored solution is wrong'
    elif L == '1':
        r, dt = run(b, '3', sol)
        res = 'BETTER' if r['status'] == 'solved' else 'PASS'
        note = f"mode 3 {r['status']} ({dt:.1f}s)"
    else:
        r, dt = run(b, L, sol)
        if r['status'] != 'solved':
            res = 'REGRESSION'; note = f"mode {L} {r['status']} after {len(r['steps'])} steps"
        else:
            res = 'PASS'; note = f"mode {L} solved, {len(r['steps'])} steps ({dt:.1f}s)"
            lower = ORDER[ORDER.index(L) - 1] if L != '1.5' else None
            if lower:
                r2, dt2 = run(b, lower, sol)
                note += f"; mode {lower} {r2['status']} ({dt2:.1f}s)"
                if r2['status'] == 'solved': res = 'BETTER'
    fails += res in ('FAIL', 'REGRESSION'); better += res == 'BETTER'
    print(f"{res:10s} level {L:3s} {b['name']:40s} {note}   [{time.time() - t0:.1f}s]")
print(f"{len(boards) - fails} pass / {fails} fail ({better} better: update their level)   total {time.time() - t_all:.1f}s")
sys.exit(1 if fails else 0)
