"""Figures 8.3a/8.3b: N-block on Board 5 (15x15, 3*): columns 11-15 by regions (after r5c12 blocks r6c11), columns 6-10 by needs."""
import sys, json; sys.path.insert(0, '/home/claude/sb')
import numpy as np
from PIL import Image, ImageDraw
from render_k import draw, _font
from b6 import GRID, STARS, XS
from engine_k import Board, State
b = Board(GRID, 3)
# region colors: median screenshot color per region, lightened 30%
raw = json.load(open('/home/claude/b6_raw.json')); cols = np.array(raw['cols'])
COL = {}
for R in b.regs:
    c = np.median([cols[r][k] for r in range(15) for k in range(15) if GRID[r][k] == R], axis=0)
    c = c + (255 - c) * 0.3
    COL[R] = '#%02x%02x%02x' % tuple(int(v) for v in c)
# checks
st = State(b)
for x in STARS: st.place(x)
st.cand -= set(XS)
C1 = range(10, 15); T = {b.col(x) for x in st.cand if x[1] in C1}
assert T == set('DGHJO') and sum(st.need(('col', c)) for c in C1) == sum(st.need(('reg', R)) for R in T) == 14
assert (5, 10) in b.nbrs((4, 11))      # r6c11 touches the r5c12 star
DEAD = {(0, 9), (7, 9), (8, 7)}
assert {x for x in st.cand if b.col(x) in T and x[1] not in C1} == DEAD
C2 = range(4, 10); live = [x for x in b.cells if x not in set(XS)]   # columns 5-10, counting regions
I = [R for R in b.regs if all(x[1] in C2 for x in live if b.col(x) == R)]
assert sorted(I) == list('BCFILM') and len(I) == len(C2)
assert {x for x in live if x[1] in C2 and b.col(x) not in I and x not in STARS} == DEAD
cs = 34; m = 34; top = m + 44
def band(path, c0, c1, color='#1d3fbf'):
    im = Image.open(path); d = ImageDraw.Draw(im)
    d.rectangle([m + c0 * cs - 2, top - 2, m + c1 * cs + 2, top + 15 * cs + 2], outline=color, width=4)
    im.save(path); return im
X0 = [x for x in XS if x != (5, 10)]
pa = draw(GRID, 'out/n5a.png', cats=STARS, xs=X0, new_xs=[(5, 10)], frames=[(4, 11)], colors=COL, cs=cs,
          title='(a) The star on r5c12 blocks r6c11')
a = band(pa, 10, 15)
pb = draw(GRID, 'out/n5b.png', cats=STARS, xs=XS, new_xs=sorted(DEAD), colors=COL, cs=cs,
          title='(b) Columns 11-15: 5 regions, X outside')
bb = band(pb, 10, 15)
W, H = a.size; out = Image.new('RGB', (2 * W + 16, H), 'white'); out.paste(a, (0, 0)); out.paste(bb, (W + 16, 0))
out.save('out/fig8_3a.png')
pc = draw(GRID, 'out/fig8_3b.png', cats=STARS, xs=XS, new_xs=sorted(DEAD),
          colors=COL, cs=cs,
          title='Columns 5-10: 6 columns, 6 regions')
band(pc, 4, 10)
print('ok')

# Figure 8.3a (new order): rows 13-15, block takes all, by needs (count of regions fails)
R3 = range(12, 15)
T3 = {b.col(x) for x in st.cand if x[0] in R3}
assert T3 == set('NO') and sum(st.need(('row', r)) for r in R3) == 6 == sum(st.need(('reg', R)) for R in T3)
D3 = {x for x in st.cand if b.col(x) in T3 and x[0] not in R3}
assert D3 == {(10, 11), (10, 12), (10, 13), (11, 2), (11, 3), (11, 11), (11, 12), (11, 13)}
from solver_bt import BT
SOL = BT(GRID, 3).solve()['solutions'][0]
assert not (D3 & SOL) and not (DEAD & SOL)
pr = draw(GRID, 'out/fig8_rows13.png', cats=STARS, xs=XS, new_xs=sorted(D3), frames=[(12, 6), (13, 8), (14, 5)],
          colors=COL, cs=cs, title='Rows 13-15: needs 6 = 6')
im = Image.open(pr); d = ImageDraw.Draw(im)
d.rectangle([m - 2, top + 12 * cs - 2, m + 15 * cs + 2, top + 15 * cs + 2], outline='#1d3fbf', width=4); im.save(pr)
print('rows ok')

# Figure 8.3b (final): columns 7-10, regions fill all, enclosed regions B, C, F, I (the app's hint)
C4 = range(6, 10)
E4 = [R for R in b.regs if st.need(('reg', R)) > 0 and st.open(('reg', R)) and all(x[1] in C4 for x in st.open(('reg', R)))]
assert sorted(E4) == list('BCFI') and sum(st.need(('col', c)) for c in C4) == 8 == sum(st.need(('reg', R)) for R in E4)
assert len([x for x in STARS if x[1] in C4]) == 4
assert {x for x in st.cand if x[1] in C4 and b.col(x) not in E4} == DEAD
p4 = draw(GRID, 'out/fig8_cols7.png', cats=STARS, xs=XS, new_xs=sorted(DEAD), colors=COL, cs=cs,
          title='Columns 7-10: needs 8 = 8')
band(p4, 6, 10)
print('cols7 ok')
