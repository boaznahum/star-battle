"""Figure 3.7: sure piece, Boaz's original case. Board 7 (10x10, 2*), his position of 2026-11-27.
Row 8 needs 2; its open cells are [r8c1-3] and [r8c7-8]; the pair touches, so it holds at most 1:
[r8c1-3] must hold a star, and r7c2 touches all of it -> X r7c2 (mode a, step 1)."""
import _sb, json, os
from engine_k import capacity
from solver_bt import BT
from mode2 import run_mode
from render_k import draw

d = json.load(open(os.path.join(str(_sb.DATA), 'board7.json')))
g, k = d['grid'], d['k']
sol = BT(g, k).solve()['solutions'][0]
stars = [(r, c) for r in range(10) for c in range(10) if d['marks'][r][c] == '*']
xs = [(r, c) for r in range(10) for c in range(10) if d['marks'][r][c] == '.']
assert not set(xs) & sol and set(stars) <= sol
st, s = run_mode(g, k, 'a', solution=sol, placed=stars, xs=xs, log=None)['steps'][0]
piece, rest = {(7, 0), (7, 1), (7, 2)}, {(7, 6), (7, 7)}
assert s['tech'] == 'surepiece' and s['group'] == ('row', 7) and set(s['key']) == piece and s['dead'] == {(6, 1)}
assert set(st.open(('row', 7))) == piece | rest and st.need(('row', 7)) == 2
assert capacity(st, rest, use_caps=False) == 1
assert all(st.b.touch((6, 1), p) for p in piece) and (6, 1) not in sol
draw(g, os.path.join(str(_sb.OUT), 'fig3_7_board7.png'), cats=stars, xs=xs, new_xs=[(6, 1)], frames=sorted(piece),
     colors=d['colors'])
print('fig_surepiece7: all claims checked')
