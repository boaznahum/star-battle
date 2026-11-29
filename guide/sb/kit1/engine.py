"""Meowdoku engine: generator + human-style step analyzer with structured output."""
import random
from itertools import combinations


class Board:
    def __init__(self, grid):
        self.g = grid
        self.n = len(grid)
        self.regs = sorted(set("".join(grid)))

    def col(self, x):
        return self.g[x[0]][x[1]]

    def touch(self, a, b):
        return a != b and abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1

    def sees(self, a, b):
        return a != b and (a[0] == b[0] or a[1] == b[1] or self.col(a) == self.col(b) or self.touch(a, b))

    # ---- solving -------------------------------------------------------
    def count_solutions(self, limit=2):
        n, g = self.n, self.g
        sols = []

        def rec(r, cols, regs, prev):
            if len(sols) >= limit:
                return
            if r == n:
                sols.append(list(prev)); return
            for c in range(n):
                if c in cols or g[r][c] in regs or (prev and abs(prev[-1] - c) <= 1):
                    continue
                rec(r + 1, cols | {c}, regs | {g[r][c]}, prev + [c])
        rec(0, frozenset(), frozenset(), [])
        return sols


class State:
    def __init__(self, b, cand=None, placed=None):
        self.b = b
        self.cand = set(cand) if cand is not None else {(r, c) for r in range(b.n) for c in range(b.n)}
        self.placed = set(placed) if placed else set()

    def copy(self):
        return State(self.b, self.cand, self.placed)

    def place(self, x):
        self.placed.add(x)
        for y in list(self.cand):
            if y == x or self.b.sees(x, y):
                self.cand.discard(y)

    def groups(self):
        b = self.b
        pr = {p[0] for p in self.placed}; pc = {p[1] for p in self.placed}; pg = {b.col(p) for p in self.placed}
        out = []
        for i in range(b.n):
            if i not in pr: out.append((("row", i), {x for x in self.cand if x[0] == i}))
        for i in range(b.n):
            if i not in pc: out.append((("col", i), {x for x in self.cand if x[1] == i}))
        for R in b.regs:
            if R not in pg: out.append((("color", R), {x for x in self.cand if b.col(x) == R}))
        return out

    def broken(self):
        return any(not s for _, s in self.groups())


def gname(g):
    k, v = g
    return f"{k} {v+1}" if k != "color" else f"color {v}"


def classify_kill(b, x, gid, s):
    """Name the kind of kill-all: which ways of seeing it uses."""
    ways = set()
    for y in s:
        if b.touch(x, y): ways.add("touch")
        elif y[0] == x[0]: ways.add("row")
        elif y[1] == x[1]: ways.add("col")
        elif b.col(y) == b.col(x): ways.add("color")
    kind = gid[0]
    if ways == {"touch"}:
        return "shape" if len(s) <= 3 else "killall"
    if ways <= {"row", "col"} and kind == "color" and len(ways) == 1:
        return "shape-color-in-line"
    if ways == {"color"} and kind in ("row", "col"):
        return "shape-line-one-color"
    if "touch" in ways and (ways - {"touch"}):
        return "extended"
    return "killall"


def find_step(st, allow=None, only=None):
    """Return the simplest step as a dict, or None.
    Order: single, kill-all family, squeeze, N-block, line-block, leftover, frame."""
    b = st.b
    G = st.groups()
    use = lambda t: only is None or t in only
    for gid, s in G:
        if use("single") and len(s) == 1:
            return dict(tech="single", place=next(iter(s)), group=gid, key=set(s), dead=set())
    # kill-all family: for each cell, smallest group it would empty
    best = None
    for x in (sorted(st.cand) if use("kill") else []):
        for gid, s in G:
            if s and x not in s and all(b.sees(x, y) for y in s):
                k = classify_kill(b, x, gid, s)
                cand = (len(s), dict(tech=k, dead={x}, group=gid, key=set(s), killer=x))
                if best is None or cand[0] < best[0]:
                    best = cand
    if best:
        return best[1]
    # squeeze
    for x in (sorted(st.cand) if use("squeeze") else []):
        rest = [(gid, {y for y in s if not b.sees(x, y) and y != x}) for gid, s in G if x not in s]
        for (a, sa), (c, sc) in combinations(rest, 2):
            if a[0] != c[0] or not sa or not sc: continue
            u = sa | sc
            for kind, f in (("row", lambda y: y[0]), ("col", lambda y: y[1]), ("color", b.col)):
                v = {f(y) for y in u}
                if len(v) == 1:
                    return dict(tech="squeeze", dead={x}, killer=x, groups=(a, c), line=(kind, v.pop()),
                                key=u)
    # blocks
    for N in range(1, 5):
        for idx, oth, kind, okind in ((0, 1, "row", "col"), (1, 0, "col", "row")):
            done = {p[idx] for p in st.placed}
            free = [i for i in range(b.n) if i not in done]
            for L in combinations(free, N):
                cells = {x for x in st.cand if x[idx] in L}
                regs = {b.col(x) for x in cells}
                inside = {R for R in regs if all(x[idx] in L for x in st.cand if b.col(x) == R)}
                if use("nblock") and len(regs) == N:
                    el = {x for x in st.cand if b.col(x) in regs and x[idx] not in L}
                    if el:
                        return dict(tech="nblock1" if N > 1 else "shape-line-one-color-b", N=N, lines=(kind, L),
                                    colors=sorted(regs), dead=el, key=cells)
                if use("nblock") and len(inside) == N:
                    el = {x for x in cells if b.col(x) not in inside}
                    if el:
                        return dict(tech="nblock2" if N > 1 else "shape-color-in-line-b", N=N, lines=(kind, L),
                                    colors=sorted(inside), dead=el,
                                    key={x for x in cells if b.col(x) in inside})
                lines = {x[oth] for x in cells}
                if use("lineblock") and len(lines) == N and N > 1:
                    el = {x for x in st.cand if x[oth] in lines and x[idx] not in L}
                    if el:
                        return dict(tech="lineblock", N=N, lines=(kind, L), other=(okind, sorted(lines)),
                                    dead=el, key=cells)
                K = N - len(inside)
                if use("leftover") and 0 < K < N:
                    left = {x for x in cells if b.col(x) not in inside}
                    lines = {x[oth] for x in left}
                    if len(lines) == K:
                        el = {x for x in st.cand if x[oth] in lines and x[idx] not in L}
                        if el:
                            return dict(tech="leftover", N=N, k=len(inside), lines=(kind, L), inside=sorted(inside),
                                        other=(okind, sorted(lines)), dead=el, key=left)
    # frame block: a rows + b cols, a,b >= 1, a+b <= 4
    pr = {p[0] for p in st.placed}; pc = {p[1] for p in st.placed}
    fr = [i for i in range(b.n) if i not in pr]; fc = [i for i in range(b.n) if i not in pc]
    for tot in (range(2, 5) if use("frame") else []):
        for a in range(1, tot):
            for R in combinations(fr, a):
                for C in combinations(fc, tot - a):
                    on = lambda x: x[0] in R or x[1] in C
                    cells = {x for x in st.cand if on(x)}
                    regs = {b.col(x) for x in cells}
                    inside = {Q for Q in regs if all(on(x) for x in st.cand if b.col(x) == Q)}
                    if len(inside) == tot:
                        el = {x for x in cells if (x[0] in R and x[1] in C) or b.col(x) not in inside}
                        if el:
                            return dict(tech="frame", rows=R, cols=C, inside=sorted(inside), dead=el,
                                        key={x for x in cells if b.col(x) in inside})
    return None


def apply(st, step):
    if "place" in step:
        st.place(step["place"])
    else:
        st.cand -= step["dead"]


def either_or(st, depth=3):
    """Short what-if on 2-cell groups. Returns a step dict or None."""
    for gid, s in st.groups():
        if len(s) != 2: continue
        outs = []
        for x in sorted(s):
            t = st.copy(); t.place(x)
            res = run(t, limit=depth)
            outs.append((x, t, res))
        alive = [(x, t) for x, t, r in outs if r is not False]
        if len(alive) == 1:
            bad = [x for x, t, r in outs if r is False][0]
            return dict(tech="eitheror", group=gid, key=set(s), dead={bad}, broken=bad)
        if len(alive) == 2:
            union = alive[0][1].cand | alive[0][1].placed | alive[1][1].cand | alive[1][1].placed
            el = st.cand - union
            if el:
                return dict(tech="eitheror-agree", group=gid, key=set(s), dead=el)
    return None


def run(st, limit=None, log=None):
    """Logic-only run. True solved, False broken, None stuck/limit."""
    steps = 0
    while len(st.placed) < st.b.n:
        if st.broken(): return False
        if limit is not None and steps >= limit: return None
        s = find_step(st)
        if s is None: return None
        if log is not None: log.append((st.copy(), s))
        apply(st, s); steps += 1
    return False if st.broken() else True


def solve_log(b, use_either=True):
    """Full human solve, logging (state_before, step). Returns (status, log)."""
    st = State(b); log = []
    while len(st.placed) < b.n:
        if st.broken(): return False, log
        s = find_step(st)
        if s is None and use_either:
            s = either_or(st)
        if s is None: return None, log
        log.append((st.copy(), s)); apply(st, s)
    return True, log


# ---- generator ---------------------------------------------------------
def random_solution(n, rng):
    for _ in range(10000):
        cols, prev = [], None
        avail = list(range(n))
        okk = True
        for r in range(n):
            ch = [c for c in avail if prev is None or abs(c - prev) > 1]
            if not ch: okk = False; break
            c = rng.choice(ch); cols.append(c); avail.remove(c); prev = c
        if okk: return cols
    return None


def grow_regions(n, sol, rng):
    lab = [[None] * n for _ in range(n)]
    letters = "ABCDEFGHIJKLMNOP"[:n]
    front = {}
    for r, c in enumerate(sol):
        lab[r][c] = letters[r]
    empty = n * n - n
    while empty:
        L = rng.choice(letters)
        cells = [(r, c) for r in range(n) for c in range(n) if lab[r][c] == L]
        nb = [(r + dr, c + dc) for r, c in cells for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= r + dr < n and 0 <= c + dc < n and lab[r + dr][c + dc] is None]
        if not nb: continue
        r, c = rng.choice(nb); lab[r][c] = L; empty -= 1
    return ["".join(row) for row in lab]


def generate(n, rng, tries=2000):
    for _ in range(tries):
        sol = random_solution(n, rng)
        g = grow_regions(n, sol, rng)
        b = Board(g)
        if len(b.count_solutions(2)) == 1:
            return b
    return None


def _connected(g, L, n):
    cells = [(r, c) for r in range(n) for c in range(n) if g[r][c] == L]
    if not cells: return False
    seen = {cells[0]}; st = [cells[0]]
    while st:
        r, c = st.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            y = (r + dr, c + dc)
            if 0 <= y[0] < n and 0 <= y[1] < n and y not in seen and g[y[0]][y[1]] == L:
                seen.add(y); st.append(y)
    return len(seen) == len(cells)


def generate_fast(n, rng, iters=300):
    sol = random_solution(n, rng)
    g = [list(r) for r in grow_regions(n, sol, rng)]
    seeds = {(r, c) for r, c in enumerate(sol)}
    for _ in range(iters):
        b = Board(["".join(r) for r in g])
        sols = b.count_solutions(2)
        if len(sols) == 1 and sols[0] == sol:
            return b
        alt = [s for s in sols if s != sol]
        if not alt:
            return None
        alt = alt[0]
        cells = [(r, c) for r, c in enumerate(alt) if (r, c) not in seeds]
        rng.shuffle(cells)
        done = False
        for r, c in cells:
            old = g[r][c]
            nbs = list({g[r + dr][c + dc] for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                        if 0 <= r + dr < n and 0 <= c + dc < n and g[r + dr][c + dc] != old})
            rng.shuffle(nbs)
            for L in nbs:
                g[r][c] = L
                if _connected(g, old, n):
                    done = True; break
                g[r][c] = old
            if done: break
        if not done:
            return None
    return None
