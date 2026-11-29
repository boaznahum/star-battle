"""Draw a Meowdoku board: colors, cats, grey X's, red new X's, black frames on key cells."""
from PIL import Image, ImageDraw, ImageFont

PALETTE = ["#f6a5c0", "#8fc7f0", "#b5e3a1", "#ffd77a", "#c9b3f2", "#ffb38a",
           "#9ee0d6", "#e6e6e6", "#f2a3a3", "#a8b8e8", "#d9e89a", "#e0b48c"]
NAMES = ["pink", "light blue", "green", "yellow", "purple", "orange",
         "teal", "grey", "red", "periwinkle", "lime", "tan"]


def color_map(grid):
    regs = sorted(set("".join(grid)))
    return {R: (PALETTE[i], NAMES[i]) for i, R in enumerate(regs)}


def _font(sz):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(f, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def draw(grid, path, cats=(), xs=(), new_xs=(), frames=(), title=None, cs=64, what_xs=(), what_cats=(), colors=None, numbered=(), light_xs=()):
    n = len(grid)
    cm = color_map(grid)
    if colors:
        cm = {k: (v, k) for k, v in colors.items()}
    m = 34  # margin for labels
    top = m + (44 if title else 0)
    W, H = m + n * cs + 14, top + n * cs + 14
    S = 2  # supersample
    im = Image.new("RGB", (W * S, H * S), "white")
    d = ImageDraw.Draw(im)
    f_lab = _font(16 * S); f_t = _font(20 * S)
    X0, Y0 = m * S, top * S
    c = cs * S
    if title:
        d.text((m * S, 12 * S), title, fill="#222", font=f_t)
    for r in range(n):
        for k in range(n):
            x, y = X0 + k * c, Y0 + r * c
            d.rectangle([x, y, x + c, y + c], fill=cm[grid[r][k]][0])
    # thin grid
    for i in range(n + 1):
        d.line([X0, Y0 + i * c, X0 + n * c, Y0 + i * c], fill="#ffffff", width=2 * S)
        d.line([X0 + i * c, Y0, X0 + i * c, Y0 + n * c], fill="#ffffff", width=2 * S)
    # region borders
    for r in range(n):
        for k in range(n):
            x, y = X0 + k * c, Y0 + r * c
            if k + 1 < n and grid[r][k] != grid[r][k + 1]:
                d.line([x + c, y, x + c, y + c], fill="#555", width=3 * S)
            if r + 1 < n and grid[r][k] != grid[r + 1][k]:
                d.line([x, y + c, x + c, y + c], fill="#555", width=3 * S)
    d.rectangle([X0, Y0, X0 + n * c, Y0 + n * c], outline="#333", width=3 * S)
    # labels
    for i in range(n):
        t = str(i + 1)
        d.text((X0 + i * c + c // 2, Y0 - 8 * S), t, fill="#444", font=f_lab, anchor="ms")
        d.text((X0 - 10 * S, Y0 + i * c + c // 2), t, fill="#444", font=f_lab, anchor="rm")

    def xmark(r, k, colr, w):
        x, y = X0 + k * c, Y0 + r * c
        p = c * 0.3
        d.line([x + p, y + p, x + c - p, y + c - p], fill=colr, width=w * S)
        d.line([x + c - p, y + p, x + p, y + c - p], fill=colr, width=w * S)

    for r, k in light_xs:
        xmark(r, k, "#c9c9c9", 2)
    for r, k in xs:
        xmark(r, k, "#7a7a7a", 3)
    for r, k in new_xs:
        xmark(r, k, "#e0201c", 6)
    for r, k in what_xs:
        xmark(r, k, "#3b6fd6", 4)
    for r, k in list(cats) + list(what_cats):
        x, y = X0 + k * c + c / 2, Y0 + r * c + c / 2 + c * 0.05
        rad = c * 0.26
        d.polygon([(x - rad * 0.95, y - rad * 0.35), (x - rad * 0.75, y - rad * 1.35), (x - rad * 0.15, y - rad * 0.85)], fill="#2b2b2b")
        d.polygon([(x + rad * 0.95, y - rad * 0.35), (x + rad * 0.75, y - rad * 1.35), (x + rad * 0.15, y - rad * 0.85)], fill="#2b2b2b")
        d.ellipse([x - rad, y - rad * 0.9, x + rad, y + rad * 0.9], fill="#2b2b2b")
        if (r, k) in set(what_cats):
            d.ellipse([x - rad * 1.45, y - rad * 1.6, x + rad * 1.45, y + rad * 1.3], outline="#3b6fd6", width=4 * S)
        for sx in (-1, 1):
            d.ellipse([x + sx * rad * 0.42 - rad * 0.14, y - rad * 0.25, x + sx * rad * 0.42 + rad * 0.14, y + rad * 0.05], fill="#ffd23f")
    for r, k in frames:
        x, y = X0 + k * c, Y0 + r * c
        o = 3 * S
        d.rectangle([x + o, y + o, x + c - o, y + c - o], outline="#000000", width=5 * S)
    f_num = _font(int(c * 0.30))
    for (r, k), num, kind in numbered:
        x, y = X0 + k * c, Y0 + r * c
        if kind == "x":
            q = c * 0.34
            d.line([x + q, y + q, x + c - q, y + c - q], fill="#e0201c", width=4 * S)
            d.line([x + c - q, y + q, x + q, y + c - q], fill="#e0201c", width=4 * S)
        else:
            cx, cy = x + c / 2, y + c / 2 + c * 0.05; rad = c * 0.22
            d.polygon([(cx - rad * 0.95, cy - rad * 0.35), (cx - rad * 0.75, cy - rad * 1.35), (cx - rad * 0.15, cy - rad * 0.85)], fill="#2b2b2b")
            d.polygon([(cx + rad * 0.95, cy - rad * 0.35), (cx + rad * 0.75, cy - rad * 1.35), (cx + rad * 0.15, cy - rad * 0.85)], fill="#2b2b2b")
            d.ellipse([cx - rad, cy - rad * 0.9, cx + rad, cy + rad * 0.9], fill="#2b2b2b")
        br = c * 0.17; bx, by = x + c - br - 2 * S, y + br + 2 * S
        d.ellipse([bx - br, by - br, bx + br, by + br], fill="#e0201c" if kind == "x" else "#2b2b2b")
        d.text((bx, by), str(num), fill="white", font=f_num, anchor="mm")
    im = im.resize((W, H), Image.LANCZOS)
    im.save(path)
    return path


def draw_fragment(cells, path, frames=(), new_xs=(), xs=(), cats=(), cs=72, labels=True, pad=0.6, r0=1, c0=1, light_xs=()):
    """Draw a piece of a bigger board with open edges.
    cells: list of strings; '.' = a cell whose color doesn't matter (drawn plain white).
    Colors by letter: G green, O orange, R red, B light blue, P pink, Y yellow, V purple."""
    LET = {"G": "#b5e3a1", "O": "#ffb38a", "R": "#f2a3a3", "B": "#8fc7f0", "P": "#f6a5c0",
           "Y": "#ffd77a", "V": "#c9b3f2", "T": "#9ee0d6", "D": "#de8cb5", "L": "#f7cfe0", ".": "#ffffff"}
    nr, nc = len(cells), len(cells[0])
    S = 2; c = cs * S; p = int(pad * c)
    m = 30 * S if labels else 0
    W, H = m + 2 * p + nc * c, m + 2 * p + nr * c
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    X0, Y0 = m + p, m + p
    # faded continuation grid around the piece
    for r in range(-1, nr + 1):
        for k in range(-1, nc + 1):
            if 0 <= r < nr and 0 <= k < nc: continue
            x, y = X0 + k * c, Y0 + r * c
            d.rectangle([x, y, x + c, y + c], outline="#e4e4e4", width=2 * S)
    # fade mask over the outer ring
    fade = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fade)
    for i in range(p):
        a = int(255 * (1 - i / p))
        fd.rectangle([X0 - p + i, Y0 - p + i, X0 + nc * c + p - i, Y0 + nr * c + p - i], outline=a)
    im = Image.composite(Image.new("RGB", (W, H), "white"), im, fade); d = ImageDraw.Draw(im)
    for r in range(nr):
        for k in range(nc):
            x, y = X0 + k * c, Y0 + r * c
            d.rectangle([x, y, x + c, y + c], fill=LET[cells[r][k]], outline="#ffffff" if cells[r][k] != "." else "#cfcfcf", width=2 * S)
    for r in range(nr):
        for k in range(nc):
            x, y = X0 + k * c, Y0 + r * c
            if k + 1 < nc and cells[r][k] != cells[r][k + 1] and "." not in (cells[r][k], cells[r][k + 1]):
                d.line([x + c, y, x + c, y + c], fill="#555", width=3 * S)
            if r + 1 < nr and cells[r][k] != cells[r + 1][k] and "." not in (cells[r][k], cells[r + 1][k]):
                d.line([x, y + c, x + c, y + c], fill="#555", width=3 * S)
    f_lab = _font(15 * S)
    if labels:
        for i in range(nc):
            d.text((X0 + i * c + c // 2, Y0 - p - 6 * S), str(i + c0), fill="#444", font=f_lab, anchor="ms")
        for i in range(nr):
            d.text((X0 - p - 8 * S, Y0 + i * c + c // 2), str(i + r0), fill="#444", font=f_lab, anchor="rm")
    def xmark(r, k, colr, w):
        x, y = X0 + k * c, Y0 + r * c; q = c * 0.3
        d.line([x + q, y + q, x + c - q, y + c - q], fill=colr, width=w * S)
        d.line([x + c - q, y + q, x + q, y + c - q], fill=colr, width=w * S)
    for r, k in light_xs: xmark(r, k, "#b9b9b9", 3)
    for r, k in xs: xmark(r, k, "#7a7a7a", 3)
    for r, k in new_xs: xmark(r, k, "#e0201c", 6)
    for r, k in cats:
        x, y = X0 + k * c + c / 2, Y0 + r * c + c / 2 + c * 0.05; rad = c * 0.26
        d.polygon([(x - rad * 0.95, y - rad * 0.35), (x - rad * 0.75, y - rad * 1.35), (x - rad * 0.15, y - rad * 0.85)], fill="#2b2b2b")
        d.polygon([(x + rad * 0.95, y - rad * 0.35), (x + rad * 0.75, y - rad * 1.35), (x + rad * 0.15, y - rad * 0.85)], fill="#2b2b2b")
        d.ellipse([x - rad, y - rad * 0.9, x + rad, y + rad * 0.9], fill="#2b2b2b")
    for r, k in frames:
        x, y = X0 + k * c, Y0 + r * c; o = 3 * S
        d.rectangle([x + o, y + o, x + c - o, y + c - o], outline="#000", width=5 * S)
    im = im.resize((W // S, H // S), Image.LANCZOS); im.save(path); return path
