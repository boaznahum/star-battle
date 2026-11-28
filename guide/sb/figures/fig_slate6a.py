"""Figure 6.2a: pressured exclusion, rule (b), Board 5 (15x15, 3*): slate needs 2, column 1 needs 1."""
import sys; import _sb
from PIL import Image, ImageDraw
from b6 import GRID, STARS, XS
from engine_k import capacity
from render_k import draw
from solver_bt import BT
import mode2, fig_nblock5 as F      # reuses the Board 5 colors
sol = BT(GRID, 3).solve()['solutions'][0]
r = mode2.run(GRID, 3, solution=sol, placed=STARS, xs=XS, log=None, tests_last=False)   # the published figure uses the old book order
st = r['steps'][22][0].copy()                     # the position of Boaz's screenshot (slate r4-7c1, r5c2 open)
E = ('reg', 'E')
assert st.open(E) == {(3, 0), (4, 0), (5, 0), (6, 0), (4, 1)} and st.need(E) == 2 and st.need(('col', 0)) == 1
dead = []
for x in sorted(st.open(E)):
    t = st.copy(); t.place(x)
    if capacity(t, t.open(E)) < t.need(E): dead.append(x)
assert dead == [(3, 0), (4, 0), (5, 0)] and {(4, 1), (6, 0)} <= sol
t = st.copy(); t.place((3, 0)); blocked = sorted(st.cand - t.cand - {(3, 0)})
xs = sorted(set(F.b.cells) - st.cand - st.placed)
cs = 34; m = 34; top = m + 44
def band(p):
    im = Image.open(p); d = ImageDraw.Draw(im)
    d.rectangle([m - 2, top - 2, m + cs + 2, top + 15 * cs + 2], outline='#1d3fbf', width=4); im.save(p); return im
a = band(draw(GRID, 'out/s6a.png', cats=sorted(st.placed), xs=xs, what_cats=[(3, 0)], what_xs=blocked,
              frames=sorted(st.open(E) - {(3, 0)}), colors=F.COL, cs=cs, title='(a) Test r4c1: slate has no room left'))
b = band(draw(GRID, 'out/s6b.png', cats=sorted(st.placed), xs=xs, new_xs=dead, new_cats=[(4, 1), (6, 0)],
              colors=F.COL, cs=cs, title='(b) X on r4-6c1; stars r5c2, r7c1'))
W, H = a.size; out = Image.new('RGB', (2 * W + 16, H), 'white'); out.paste(a, (0, 0)); out.paste(b, (W + 16, 0))
out.save('out/fig6_2a.png'); print('ok', blocked)
