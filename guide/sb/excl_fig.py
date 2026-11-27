"""Exclusion picture, two panels like the guide's tiling pictures:
A: a test star (blue ring) and the region cells it blocks (blue X).
B: the cells left, tiled into colored boxes: fewer boxes than the need -> the test cell gets an X.
excl_figure(region, test, blocked, pieces, path, need, rows=(r0,nr), cols=(c0,nc), dark_x=())
  region: set of (r, c) 1-based; pieces: [(fill, dark, (box_top_r, box_left_c), cells)]"""
import sys; sys.path.insert(0, '/home/claude/sb')
from PIL import Image, ImageDraw
from render_k import _font, _star
from shapes_k import placements

def _panel(title, region, R0, C0, NR, NC, pieces=(), test=None, blocked=(), dark_x=(), cs=64):
    S = 2; c = cs * S; m = 34 * S; top = m + 64 * S
    W = m + NC * c + 20 * S; H = top + NR * c + 16 * S
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    for j, line in enumerate(title.split('\n')): d.text((m - 20 * S, (8 + 24 * j) * S), line, fill='#222', font=_font(18 * S))
    X0, Y0 = m, top
    col = {x: p[0] for p in pieces for x in p[3]}
    for r in range(NR):
        for k in range(NC):
            x, y = X0 + k * c, Y0 + r * c; cell = (r + R0, k + C0)
            d.rectangle([x, y, x + c, y + c], fill=col.get(cell, '#c9d3d8' if cell in region else '#ffffff'), outline='#cfcfcf', width=2 * S)
    for (r, k) in region:
        x, y = X0 + (k - C0) * c, Y0 + (r - R0) * c
        for dr, dk, seg in ((-1, 0, [x, y, x + c, y]), (1, 0, [x, y + c, x + c, y + c]), (0, -1, [x, y, x, y + c]), (0, 1, [x + c, y, x + c, y + c])):
            if (r + dr, k + dk) not in region: d.line(seg, fill='#333', width=5 * S)
    f = _font(15 * S)
    for i in range(NC): d.text((X0 + i * c + c // 2, top - 8 * S), str(i + C0), fill='#444', font=f, anchor='ms')
    for i in range(NR): d.text((X0 - 10 * S, Y0 + i * c + c // 2), str(i + R0), fill='#444', font=f, anchor='rm')
    for fill, dark, (br, bc), cells in pieces:
        x, y = X0 + (bc - C0) * c, Y0 + (br - R0) * c; o = 6 * S; L = 2 * c - 2 * o; seg = 14 * S
        for (a, b, h) in ((x + o, y + o, 1), (x + o, y + 2 * c - o, 1), (x + o, y + o, 0), (x + 2 * c - o, y + o, 0)):
            t = 0
            while t < L:
                e = min(t + seg, L); d.line([a + t, b, a + e, b] if h else [a, b + t, a, b + e], fill=dark, width=4 * S); t += 2 * seg
    def xm(r, k, colr, w):
        x, y = X0 + (k - C0) * c, Y0 + (r - R0) * c; q = c * 0.3
        d.line([x + q, y + q, x + c - q, y + c - q], fill=colr, width=w * S); d.line([x + c - q, y + q, x + q, y + c - q], fill=colr, width=w * S)
    for p in dark_x: xm(*p, '#3f3f3f', 3)
    for p in blocked: xm(*p, '#3b6fd6', 5)
    if test:
        x, y = X0 + (test[1] - C0) * c + c / 2, Y0 + (test[0] - R0) * c + c / 2
        _star(d, x, y, c * 0.33); d.ellipse([x - c * 0.44, y - c * 0.44, x + c * 0.44, y + c * 0.44], outline='#3b6fd6', width=4 * S)
    return im.resize((W // S, H // S), Image.LANCZOS)

def excl_figure(region, test, blocked, pieces, path, need, rows, cols, dark_x=()):
    region = set(region); left = [x for x in region if x not in set(blocked) and x not in set(dark_x)]
    assert set().union(*[p[3] for p in pieces]) == set(left), "pieces must cover exactly the cells left"
    assert not placements(left, need), "the cells left can still hold the need: no exclusion"
    t = f"r{test[0]}c{test[1]}"
    a = _panel(f"A. Test a star on {t}:\nit blocks the blue X's", region, rows[0], cols[0], rows[1], cols[1], test=test, blocked=blocked, dark_x=dark_x)
    b = _panel(f"B. Left: {len(pieces)} boxes, room {len(pieces)},\nneeds {need} -> {t} gets an X", region, rows[0], cols[0], rows[1], cols[1], pieces=pieces, test=test, blocked=blocked, dark_x=dark_x)
    w, h = a.size; out = Image.new('RGB', (2 * w + 24, h), 'white'); out.paste(a, (0, 0)); out.paste(b, (w + 24, 0)); out.save(path)
    return path
