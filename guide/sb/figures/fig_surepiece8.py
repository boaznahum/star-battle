"""Figures 3.5 and 3.6: sure piece (no test star), Board 8 (10x10, 2*), mode a from the empty board.
3.5: green's piece [r6c6-7] holds its star -> X r7c6-7 (step 4).
3.6: blue's piece [r2-3c4; r4c2-4] (every cell r3c3 touches) holds a star -> X r3c3 (step 8).
Checked: the rest of the group holds at most need - 1, the X's touch the whole piece and are off mode d's solution."""
import _sb, json, os
from engine_k import capacity
from solver_bt import BT
from mode2 import run_mode
from render_k import draw

d = json.load(open(os.path.join(str(_sb.DATA), 'board8.json')))
g, k = d['grid'], d['k']
sol = BT(g, k).solve()['solutions'][0]
steps = run_mode(g, k, 'a', solution=sol, log=None)['steps']
allc = {(i, j) for i in range(10) for j in range(10)}


def fig(i, region, piece, dead, path):
    st, s = steps[i]
    assert s['tech'] == 'surepiece' and s['group'] == ('reg', region), s
    op = set(st.open(('reg', region)))
    assert set(s['key']) == piece <= op and s['dead'] == dead, s
    assert capacity(st, op - piece, use_caps=False) < st.need(('reg', region))     # the rest can't hold the need
    assert all(st.b.touch(x, p) for x in dead for p in piece) and not dead & sol
    stars = sorted(st.placed)
    draw(g, os.path.join(str(_sb.OUT), path), cats=stars, xs=sorted(allc - set(st.cand) - set(stars)),
         new_xs=sorted(dead), frames=sorted(piece), colors=d['colors'])


fig(3, 'F', {(5, 5), (5, 6)}, {(6, 5), (6, 6)}, 'fig3_5_surepiece.png')
fig(7, 'B', {(1, 3), (2, 3), (3, 1), (3, 2), (3, 3)}, {(2, 2)}, 'fig3_6_anypiece.png')
print('fig_surepiece8: all claims checked')
