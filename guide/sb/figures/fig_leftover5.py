"""Figure 10.1a: the leftover as a group, Board 5 (15x15, 3*), Boaz's position of 2026-11-25 00:57."""
import sys; sys.path.insert(0, '/home/claude/sb')
from PIL import Image, ImageDraw
from b6 import GRID
from engine_k import Board, State, capacity
from render_k import draw
from solver_bt import BT
import fig_nblock5 as F
m = open('/home/claude/sb/data/board5_marks_1125.txt').read().split()
b = Board(GRID, 3); st = State(b)
for r in range(15):
    for c in range(15):
        if m[r][c] == '*': st.place((r, c))
st.cand = {(r, c) for r in range(15) for c in range(15) if m[r][c] == '_'}
L = (13, 14)
S = sum(st.need(('row', i)) for i in L)
enc = [R for R in b.regs if st.need(('reg', R)) > 0 and st.open(('reg', R)) and all(x[0] in L for x in st.open(('reg', R)))]
Rn = sum(st.need(('reg', R)) for R in enc)
rest = {x for x in st.cand if x[0] in L and b.col(x) not in enc}
assert S == 3 and enc == ['O'] and Rn == 1 and rest == {(13, 1), (13, 3), (14, 1), (14, 2), (14, 3)}
need = S - Rn
dead = []
for x in sorted(rest):
    t = st.copy(); t.place(x)
    left = rest & t.cand
    if 1 + capacity(t, left, use_caps=False) < need: dead.append(x)
assert dead == [(14, 2)]
sol = BT(GRID, 3).solve()['solutions'][0]; assert (14, 2) not in sol
t = st.copy(); t.place((14, 2)); blocked = sorted((st.cand - t.cand - {(14, 2)}) & rest)
xs = sorted(set(b.cells) - st.cand - st.placed)
cs = 34; mg = 34; top = mg + 44
p = draw(GRID, 'out/fig10_1a.png', cats=sorted(st.placed), xs=xs, what_cats=[(14, 2)], what_xs=blocked,
         frames=sorted(rest - {(14, 2)}), colors=F.COL, cs=cs, title='Rows 14-15: 3 - 1 = 2 left for purple')
im = Image.open(p); d = ImageDraw.Draw(im)
d.rectangle([mg - 2, top + 13 * cs - 2, mg + 15 * cs + 2, top + 15 * cs + 2], outline='#1d3fbf', width=4); im.save(p)
print('ok', blocked)
