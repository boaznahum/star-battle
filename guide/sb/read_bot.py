"""Read the region grid from an r/starbattle "Star Battle Bot" screenshot (2026-12-06).
Usage (from guide/sb): python3 read_bot.py <image> N [threshold]
Finds the board's dark outer frame by itself (longest dark runs), splits it into N x N cells, measures each
border's thickness and flood-fills the regions; prints the box, the border values (two clear groups = a clean
read) and the grid as ROW1,ROW2,... When the frame is found wrong (e.g. a phone's black status bar), give the
grid box by hand: BOX=x0,x1,y0,y1 python3 read_bot.py <image> N. Stars and X's on the board are ignored.
Always check the result against the screenshot (draw it and compare) before using it.
"""
import _sb
import sys
from PIL import Image
import numpy as np
img, N = sys.argv[1], int(sys.argv[2])
a = np.asarray(Image.open(img).convert('RGB')).astype(int)
H, W, _ = a.shape
dark = (a[:,:,0] < 110) & (a[:,:,1] < 140) & (a[:,:,2] < 150) & (a.sum(2) < 330)
def longest(v):
    best = cur = 0
    for x in v:
        cur = cur + 1 if x else 0; best = max(best, cur)
    return best
colrun = np.array([longest(dark[:, x]) for x in range(W)])
m = colrun.max(); xs = np.where(colrun > 0.85 * m)[0]
x0, x1 = xs.min(), xs.max()
rowrun = np.array([longest(dark[y, x0:x1+1]) for y in range(H)])
ys = np.where(rowrun > 0.85 * (x1 - x0))[0]; y0, y1 = ys.min(), ys.max()
import os
if os.environ.get('BOX'): x0, x1, y0, y1 = map(int, os.environ['BOX'].split(','))
cw = (x1 - x0) / N; ch = (y1 - y0) / N
t = max(3, int(cw * 0.12))
def thick(x, y, horiz):
    # fraction of dark pixels across a border at (x,y) over a short segment
    if horiz:  # vertical border line at x: scan horizontally, sample several y
        return max(sum(dark[int(y+dy), int(x)+d] for d in range(-t, t+1)) for dy in (-cw*.2, 0, cw*.2))
    return max(sum(dark[int(y)+d, int(x+dx)] for d in range(-t, t+1)) for dx in (-ch*.2, 0, ch*.2))
V = {(r, c): thick(x0 + (c+1)*cw, y0 + (r+.5)*ch, True) for r in range(N) for c in range(N-1)}
Hh = {(r, c): thick(x0 + (c+.5)*cw, y0 + (r+1)*ch, False) for r in range(N-1) for c in range(N)}
vals = sorted(list(V.values()) + list(Hh.values()))
thr = int(sys.argv[3]) if len(sys.argv) > 3 else (min(vals) + max(vals)) / 2
lab = [[None]*N for _ in range(N)]; L = 0; letters = "ABCDEFGHIJKLMNOP"
for r in range(N):
    for c in range(N):
        if lab[r][c] is None:
            st = [(r, c)]; lab[r][c] = letters[L]
            while st:
                i, j = st.pop()
                for ni, nj, w in ((i, j+1, V.get((i, j))), (i, j-1, V.get((i, j-1))), (i+1, j, Hh.get((i, j))), (i-1, j, Hh.get((i-1, j)))):
                    if 0 <= ni < N and 0 <= nj < N and lab[ni][nj] is None and w is not None and w < thr:
                        lab[ni][nj] = letters[L]; st.append((ni, nj))
            L += 1
print(f"box x {x0}-{x1} y {y0}-{y1}, thr {thr}, border values {sorted(set(vals))}")
print('regions', L)
print(",".join("".join(r) for r in lab))
