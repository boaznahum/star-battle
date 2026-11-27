"""Figure 8.3d: counting with pieces (Boaz's idea), practice board 8x8 2*: rows 7-8, X r6c6."""
import sys, pickle; sys.path.insert(0, '/home/claude/sb')
from PIL import Image, ImageDraw
from engine_k import Board, State, find_step
from pieces import rule_nblock_pieces, exact_pieces
from render_k import draw
from solver_bt import BT
G, k, pl, cand = pickle.load(open('/home/claude/ex8.pkl', 'rb'))
b = Board(G, k); st = State(b, cand, pl)
sol = BT(G, k).solve()['solutions'][0]
assert find_step(st) is None                       # no guide rule applies (mode 2 stuck)
s = rule_nblock_pieces(st)
assert s['how'] == 'block takes all' and s['lines'] == ('row', (6, 7)) and s['dead'] == {(5, 5)} and not (s['dead'] & sol)
assert [sorted(p) for p in exact_pieces(st, 'F')] and exact_pieces(st, 'H') is None
xs = sorted(set(b.cells) - cand)
cs = 56; m = 34; top = m + 44
p = draw(G, 'out/fig8_3d.png', xs=xs, new_xs=[(5, 5)], frames=[(6, 1), (7, 1), (6, 3), (7, 3)],
         cs=cs, title='Rows 7-8 need 4: 1 + 1 + 2')
im = Image.open(p); d = ImageDraw.Draw(im)
d.rectangle([m - 2, top + 6 * cs - 2, m + 8 * cs + 2, top + 8 * cs + 2], outline='#1d3fbf', width=4)
# dashed boxes for the other piece of orange (F) and yellow (G)
def dbox(r0, c0, r1, c1, col):
    x0, y0, x1, y1 = m + c0 * cs + 4, top + r0 * cs + 4, m + c1 * cs - 4, top + r1 * cs - 4
    for (a, bb, c, dd) in ((x0, y0, x1, y0), (x0, y1, x1, y1), (x0, y0, x0, y1), (x1, y0, x1, y1)):
        L = ((c - a) ** 2 + (dd - bb) ** 2) ** .5; n = int(L // 10)
        for i in range(0, n, 2):
            d.line([a + (c - a) * i / n, bb + (dd - bb) * i / n, a + (c - a) * (i + 1) / n, bb + (dd - bb) * (i + 1) / n], fill=col, width=3)
dbox(4, 0, 6, 2, '#222'); dbox(6, 1, 8, 3, '#222'); dbox(4, 3, 6, 5, '#222'); dbox(6, 3, 8, 5, '#222')
im.save(p); print('ok')
