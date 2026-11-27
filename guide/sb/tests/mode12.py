"""Mode 1-2 test: every board in data/mode12_boards.json must have one solution (mode 1, solver_bt)
and be solved by mode 2 (the guide's rules, no-test rules first), every step agreeing with mode 1.
Usage: python3 tests/mode12.py      (prints one line per board with its times, then the total)"""
import sys, json, time; import _sb
t_start = time.time()
from solver_bt import BT
import mode2
t_import = time.time() - t_start
boards = json.load(open(_sb.DATA + '/mode12_boards.json'))['boards']
print(f"{len(boards)} boards in the mode 1-2 test")
fails = 0
for b in boards:
    stars = [tuple(x) for x in b.get('stars', [])]; xs = [tuple(x) for x in b.get('xs', [])]
    t = time.time(); r1 = BT(b['grid'], b['k']).solve(); t1 = time.time() - t
    ok1 = r1['status'] == 'unique'
    t2 = 0; st2 = '-'; n2 = 0
    if ok1:
        sol = r1['solutions'][0]
        t = time.time(); r2 = mode2.run(b['grid'], b['k'], solution=sol, placed=stars, xs=xs, log=None); t2 = time.time() - t
        st2, n2 = r2['status'], len(r2['steps'])
    ok = ok1 and st2 == 'solved'; fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {b['name']:55s} mode 1: {r1['status']:8s} {t1:6.2f}s   mode 2: {st2:6s} {n2:3d} steps {t2:6.2f}s")
tot = time.time() - t_start
print(f"{len(boards) - fails} pass / {fails} fail   total {tot:.1f}s (loading the tools {t_import:.1f}s)")
sys.exit(1 if fails else 0)
