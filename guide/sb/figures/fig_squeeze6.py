"""Figure 6.3a: squeeze on r2c3, Board 6 (10x10, 2*), Boaz's position of 2026-11-26.
Inputs: data/board6.json (grid G and marks from the screenshot), the screenshot for colors (optional)."""
import sys, json; sys.path.insert(0, '/home/claude/sb')
from PIL import Image, ImageDraw
from engine_k import Board, State
from render_k import draw
from solver_bt import BT
d = json.load(open('/home/claude/sb/data/board6.json')); G = d['G']; m = d['marks']
S = [(r, c) for r in range(10) for c in range(10) if m[r][c] == '*']
X = [(r, c) for r in range(10) for c in range(10) if m[r][c] == '.']
# region colors sampled from Boaz's screenshot (2026-11-26), lightened 30%
COL = {'A': '#a2a9bc', 'B': '#b4a8af', 'C': '#b8a3ab', 'D': '#a6b4bb', 'E': '#b2aaae', 'F': '#abb4b1', 'G': '#a7acb7', 'H': '#bbb6a4', 'I': '#aea2bb', 'J': '#a6bbb3'}
b = Board(G, 2); st = State(b); [st.place(x) for x in S]; st.cand -= set(X)
sol = BT(G, 2).solve()['solutions'][0]
t = st.copy(); t.place((1, 2)); blocked = sorted(st.cand - t.cand - {(1, 2)})
left = sorted(t.open(('col', 1)) | t.open(('col', 3)))
assert all(G[r][c] == 'I' for r, c in left) and t.need(('reg', 'I')) == 2 and (1, 2) not in sol
cs = 56; mg = 34; top = mg + 44
pa = draw(G, 'out/sq_a.png', cats=S, xs=X, what_cats=[(1, 2)], what_xs=blocked, frames=left, colors=COL, cs=cs,
          title='(a) Test star on r2c3')
im = Image.open(pa); dr = ImageDraw.Draw(im)
for c in (1, 3): dr.rectangle([mg + c * cs - 2, top - 2, mg + (c + 1) * cs + 2, top + 10 * cs + 2], outline='#1d3fbf', width=4)
im.save(pa)
pb = draw(G, 'out/sq_b.png', cats=S, xs=X, new_xs=[(1, 2)], colors=COL, cs=cs, title='(b) So r2c3 gets an X')
a = Image.open(pa); bb = Image.open(pb); W, H = a.size
o = Image.new('RGB', (2 * W + 16, H), 'white'); o.paste(a, (0, 0)); o.paste(bb, (W + 16, 0)); o.save('out/fig6_3a.png')
print('ok')
