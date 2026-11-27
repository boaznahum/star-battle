"""Figure 4.3d: brown region 14 (real board, 15x15, 3*): tiling needs 4 boxes; test a star, then tile what's left."""
import sys; sys.path.insert(0, '/home/claude/sb')
from PIL import Image, ImageDraw
from render_k import _font, _star
from engine_k import Board, State, capacity
reg = {(1,8),(1,9),(2,8),(2,9),(2,10),(3,8),(3,9),(3,10),(4,10)}
outx = {(2,7),(1,10),(3,11),(4,8),(4,9),(4,11),(5,11)}
R = range(1, 6); C = range(7, 12); cs = 70; m = 40; S = 2
BLUE = '#3b6fd6'; RED = '#e0201c'
nb = lambda a, b: a != b and abs(a[0]-b[0]) <= 1 and abs(a[1]-b[1]) <= 1

# checks
def minboxes(cells):
    import itertools
    boxes = {(r0, c0) for (r, c) in cells for r0 in (r-1, r) for c0 in (c-1, c)}
    for k in range(1, 6):
        for combo in itertools.combinations(boxes, k):
            cov = {(r0+i, c0+j) for r0, c0 in combo for i in (0, 1) for j in (0, 1)}
            if cells <= cov: return k
def room(cells):
    import itertools
    best = 0
    for k in range(1, 5):
        for combo in itertools.combinations(sorted(cells), k):
            if not any(nb(a, b) for a in combo for b in combo): best = k
    return best
assert minboxes(reg) == 4
for t in ((2,9), (3,9)):
    left = {x for x in reg if x != t and not nb(x, t)}
    assert 1 + room(left) == 2, t
for x in reg - {(2,9), (3,9)}:
    left = {y for y in reg if y != x and not nb(x, y)}
    assert 1 + room(left) >= 3, x   # the other cells survive the test

def panel(title, pieces=(), test=None, blue=(), red=(), frames=()):
    W = m + len(C)*cs + 12; H = m + 34 + len(R)*cs + 12
    im = Image.new('RGB', (W*S, H*S), 'white'); d = ImageDraw.Draw(im)
    f = _font(15*S); ft = _font(16*S)
    X0, Y0 = m*S, (m+34)*S; c = cs*S
    d.text((8*S, 6*S), title, fill='#222', font=ft)
    pc = {}
    for col, p in pieces:
        for x in p: pc[x] = col
    for i, r in enumerate(R):
        d.text((X0-8*S, Y0+i*c+c//2), str(r), fill='#444', font=f, anchor='rm')
        for j, cc in enumerate(C):
            x, y = X0+j*c, Y0+i*c
            fill = pc.get((r, cc), '#c2b59b' if (r, cc) in reg else 'white')
            d.rectangle([x, y, x+c, y+c], fill=fill, outline='#c8c8c8', width=2*S)
    for j, cc in enumerate(C):
        d.text((X0+j*c+c//2, Y0-6*S), str(cc), fill='#444', font=f, anchor='ms')
    pos = lambda r, cc: (X0+(cc-7)*c, Y0+(r-1)*c)
    for (r, cc) in reg:
        x, y = pos(r, cc)
        for dr, dc, seg in ((-1,0,[x,y,x+c,y]),(1,0,[x,y+c,x+c,y+c]),(0,-1,[x,y,x,y+c]),(0,1,[x+c,y,x+c,y+c])):
            if (r+dr, cc+dc) not in reg: d.line(seg, fill='#222', width=4*S)
    def xm(r, cc, col, w):
        x, y = pos(r, cc); p = c*.3
        d.line([x+p, y+p, x+c-p, y+c-p], fill=col, width=w*S); d.line([x+c-p, y+p, x+p, y+c-p], fill=col, width=w*S)
    for x in outx: xm(*x, '#8a8a8a', 3)
    for x in blue: xm(*x, BLUE, 4)
    for x in red: xm(*x, RED, 6)
    for (r, cc) in frames:
        x, y = pos(r, cc); o = 3*S
        d.rectangle([x+o, y+o, x+c-o, y+c-o], outline='#000', width=4*S)
    if test:
        x, y = pos(*test); cx, cy = x+c/2, y+c/2
        _star(d, cx, cy, c*.33); d.ellipse([cx-c*.44, cy-c*.44, cx+c*.44, cy+c*.44], outline=BLUE, width=4*S)
    return im.resize((W, H), Image.LANCZOS)

P = [('#f2a3a3', {(1,8),(1,9),(2,8),(2,9)}), ('#8fc7f0', {(3,8),(3,9)}), ('#b5e3a1', {(2,10),(3,10)}), ('#ffd77a', {(4,10)})]
a = panel('(a) Needs 3, takes 4 boxes', pieces=P)
b = panel('(b) Test r2c9: 1 cell left', test=(2,9), blue=[(1,8),(1,9),(2,8),(2,10),(3,8),(3,9),(3,10)], frames=[(4,10)])
cc = panel('(c) Test r3c9: one piece left', test=(3,9), blue=[(2,8),(2,9),(2,10),(3,8),(3,10),(4,10)],
           pieces=[('#ffd77a', {(1,8),(1,9)})])
dd = panel('(d) Result: X on r2c9, r3c9', red=[(2,9),(3,9)])
W, H = a.size
out = Image.new('RGB', (2*W+20, 2*H+20), 'white')
for i, p in enumerate((a, b, cc, dd)):
    out.paste(p, ((i % 2)*(W+20), (i//2)*(H+20)))
out.save('/home/claude/sb/out/fig4_3d.png'); print('ok', out.size)
