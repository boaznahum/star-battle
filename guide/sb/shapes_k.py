"""Star Battle shape analyser (any k).

A *shape* is a set of open cells that must hold exactly `s` stars (for example a region's last open
cells, needing s more stars). The analyser lists every way to place s non-touching stars in it and reports:
  - inside stars : cells that hold a star in every way
  - inside X     : cells that hold a star in no way
  - outside X    : cells next to the shape that touch a star in every way
                   (a star there would leave the shape unable to hold s stars)
It only uses touching, not row/column/region pressure, so every deduction holds on any board.

Usage:
    python3 shapes_k.py            # print the catalogue (Kris's shapes) for s = 2 and s = 3
    from shapes_k import analyse, CATALOGUE, draw_sheet
"""
import itertools

# Shapes as lists of (row, col). Names follow Kris's guide (tromino, tetrominoes, pentominoes, 2x3); U5 added.
# Shapes that fit in one 2x2 box (O4, the L-tromino) hold at most 1 star.
CATALOGUE = {
    'I3 (1×3)': [(0, 0), (0, 1), (0, 2)],
    'T4': [(0, 0), (0, 1), (0, 2), (1, 1)],
    'S4': [(0, 1), (0, 2), (1, 0), (1, 1)],
    'L4': [(0, 0), (1, 0), (2, 0), (2, 1)],
    'I4 (1×4)': [(0, 0), (0, 1), (0, 2), (0, 3)],
    'P5': [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0)],
    'F5': [(0, 1), (0, 2), (1, 0), (1, 1), (2, 1)],
    'L5': [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1)],
    'N5': [(0, 1), (1, 1), (2, 0), (2, 1), (3, 0)],
    'W5': [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)],
    'Y5': [(0, 1), (1, 0), (1, 1), (2, 1), (3, 1)],
    'Z5': [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2)],
    'U5': [(0, 0), (0, 2), (1, 0), (1, 1), (1, 2)],
    'V5': [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
    'T5': [(0, 0), (0, 1), (0, 2), (1, 1), (2, 1)],
    'X5 (plus)': [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)],
    'I5 (1×5)': [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)],
    '2×3': [(r, c) for r in range(2) for c in range(3)],
}


def touch(a, b):
    return a != b and abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1


def normalise(cells):
    r0 = min(r for r, c in cells); c0 = min(c for r, c in cells)
    return sorted((r - r0, c - c0) for r, c in cells)


def placements(cells, s):
    return [p for p in itertools.combinations(sorted(cells), s)
            if all(not touch(a, b) for a, b in itertools.combinations(p, 2))]


def analyse(cells, s):
    """Return dict(ways, inside_star, inside_x, outside_x) for a shape that must hold s stars."""
    cells = normalise(cells)
    P = placements(cells, s)
    if not P:
        return dict(ways=0, inside_star=[], inside_x=list(cells), outside_x=[], impossible=True)
    cs = set(cells)
    inside_star = sorted(set.intersection(*[set(p) for p in P]))
    used = set().union(*[set(p) for p in P])
    inside_x = sorted(cs - used)
    ring = {(r + dr, c + dc) for r, c in cells for dr in (-1, 0, 1) for dc in (-1, 0, 1)} - cs
    outside_x = sorted(y for y in ring if all(any(touch(y, z) for z in p) for p in P))
    return dict(ways=len(P), inside_star=inside_star, inside_x=inside_x, outside_x=outside_x, impossible=False)


def describe(name, cells, s):
    a = analyse(cells, s)
    if a['impossible']:
        return f"{name}: cannot hold {s} stars (a mistake)"
    return (f"{name}: {a['ways']} ways; stars {a['inside_star']}; inside X {a['inside_x']}; "
            f"outside X {a['outside_x']}")


def canon(cells):
    """Canonical form under the 8 turns/mirrors."""
    forms = []
    for t in range(8):
        cs = list(cells)
        for _ in range(t % 4): cs = [(c, -r) for r, c in cs]
        if t >= 4: cs = [(r, -c) for r, c in cs]
        forms.append(tuple(normalise(cs)))
    return min(forms)


def polyominoes(n):
    """All free polyominoes of n cells (n=5: 12, n=6: 35, n=7: 108)."""
    P = {((0, 0),)}
    for _ in range(n - 1):
        nxt = set()
        for p in P:
            s = set(p)
            for r, c in p:
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    y = (r + dr, c + dc)
                    if y not in s: nxt.add(canon(list(s | {y})))
        P = nxt
    return sorted(P)


def catalogue_for(s, sizes):
    """Every shape of the given sizes that can hold s stars, sorted by number of ways.
    Used for the 3-star figure (Figure 5.6): catalogue_for(3, (5, 6))."""
    out = []
    for n in sizes:
        sub = [(n, p, analyse(list(p), s)) for p in polyominoes(n)]
        sub = [x for x in sub if not x[2]['impossible']]
        sub.sort(key=lambda x: (x[2]['ways'], -len(x[2]['inside_star'])))
        out += [(f"{n}-{i} ({a['ways']} way{'s' if a['ways'] > 1 else ''})", list(p)) for i, (n, p, a) in enumerate(sub, 1)]
    return out


def best_tiling(cells, s):
    """Split the shape's possible star cells (all cells minus inside X's) into exactly s pieces that each
    fit in one 2x2 box (so each piece holds exactly one star). Prefers tilings with lone cells.
    Returns a list of sets, or None when no such tiling exists."""
    import sys
    sys.path.insert(0, '/home/claude/sb')
    from engine_k import tilings
    a = analyse(cells, s)
    if a['impossible']: return None
    live = [(r + 2, c + 2) for r, c in normalise(cells) if (r, c) not in set(a['inside_x'])]
    T = [t for t in tilings(live, 40, s, limit=400) if len(t) == s]
    if not T: return None
    best = max(T, key=lambda t: (sum(len(p) == 1 for p in t), -max(len(p) for p in t)))
    return [{(r - 2, c - 2) for r, c in p} for p in sorted(best, key=min)]


PIECE_COLORS = ['#ef8a84', '#8fbdf5', '#9bd58e', '#f5cf6b']   # red, blue, green, yellow (as in Kris's guide)


def draw_sheet(items, path, s, cols=4, cs=40, label_font=18):
    """items: list of (name, cells). Draws each shape with a 1-cell white ring, black stars,
    red X's inside and outside. Shapes that cannot hold s stars are drawn with a grey label."""
    import sys
    sys.path.insert(0, '/home/claude/sb')
    from render_k import draw_fragment, _font
    from PIL import Image, ImageDraw
    tiles = []
    for name, cells in items:
        cells = normalise(cells)
        a = analyse(cells, s)
        R = max(r for r, c in cells) + 3; C = max(c for r, c in cells) + 3
        T = best_tiling(cells, s)
        letter = {}
        if T:
            for i, p in enumerate(T):
                for x in p: letter[x] = 'abcd'[i]
        def lt(x):
            if x not in cells: return '.'
            return letter.get(x, 'w' if T else 'T')
        rows = ["".join(lt((r - 1, c - 1)) for c in range(C)) for r in range(R)]
        sh = lambda L: [(r + 1, c + 1) for r, c in L]
        f = f'/tmp/_shape_{len(tiles)}.png'
        near = [y for y in a['outside_x'] + a['inside_x'] if any(touch(y, z) for z in a['inside_star'])]
        far = [y for y in a['outside_x'] + a['inside_x'] if y not in near]
        pal = {'T': '#c8c1a4', 'w': '#ffffff', 'a': PIECE_COLORS[0], 'b': PIECE_COLORS[1], 'c': PIECE_COLORS[2],
               'd': PIECE_COLORS[3]}
        draw_fragment(rows, f, cats=sh(a['inside_star']), new_xs=sh(far), light_xs=sh(near),
                      labels=False, cs=cs, pad=0.1, colors=pal)
        img = Image.open(f).convert('RGB'); dd = ImageDraw.Draw(img)
        c2 = cs; p0 = int(0.1 * cs * 2) // 2
        cset = set(cells)
        for (r, c) in cells:   # thick outline around the shape, as in Kris's guide
            x, y = p0 + (c + 1) * c2, p0 + (r + 1) * c2
            if (r - 1, c) not in cset: dd.line([(x, y), (x + c2, y)], fill='black', width=4)
            if (r + 1, c) not in cset: dd.line([(x, y + c2), (x + c2, y + c2)], fill='black', width=4)
            if (r, c - 1) not in cset: dd.line([(x, y), (x, y + c2)], fill='black', width=4)
            if (r, c + 1) not in cset: dd.line([(x + c2, y), (x + c2, y + c2)], fill='black', width=4)
        tiles.append((name, img, a))
    AL = int(cs * 1.1)  # arrow length
    W = max(t.width for _, t, _ in tiles) + 20 + 2 * AL; H = max(t.height for _, t, _ in tiles) + 44
    rows = (len(tiles) + cols - 1) // cols
    im = Image.new('RGB', (W * cols, H * rows), 'white'); d = ImageDraw.Draw(im); fn = _font(label_font)
    red = '#e02020'
    for i, (name, t, a) in enumerate(tiles):
        x, y = (i % cols) * W, (i // cols) * H
        px, py = x + (W - t.width) // 2, y + 6 + (H - 44 - t.height) // 2
        im.paste(t, (px, py))
        cells = normalise(items[i][1])
        if s >= 1 and len({r for r, c in cells}) == 1 and len(cells) >= 2:
            # a shape in one line holding all k stars of that line: the rest of the line gets an X.
            # Arrows on both ends, as in Kris's guide.
            cy = py + t.height // 2
            for x0, x1 in ((px - 6, px - 6 - AL), (px + t.width + 6, px + t.width + 6 + AL)):
                d.line([(x0, cy), (x1, cy)], fill=red, width=5)
                sgn = 1 if x1 > x0 else -1
                d.polygon([(x1 + sgn * 4, cy), (x1 - sgn * 12, cy - 9), (x1 - sgn * 12, cy + 9)], fill=red)
        lab = name + ("  (impossible)" if a['impossible'] else "")
        d.text((x + W // 2, y + H - 20), lab, fill='#222' if not a['impossible'] else '#999', font=fn, anchor='mm')
    im.save(path)
    return path


if __name__ == '__main__':
    for s in (2, 3):
        print(f"--- shapes that must hold {s} stars ---")
        for name, cells in CATALOGUE.items():
            print(describe(name, cells, s))
