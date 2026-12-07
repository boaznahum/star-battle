"""Star Battle k★ engine: Board, State, capacity, book rules in book order, either-or, solver, generator.

Group ids: ('row', i), ('col', i), ('reg', letter). Cells are (r, c), 0-based.
Every rule returns a dict with 'tech' and either 'place' (a star) or 'dead' (cells that get an X).
"""
import itertools, random
from functools import lru_cache

KINDS = ('row', 'col', 'reg')


class Board:
    def __init__(self, grid, k):
        self.g = list(grid); self.n = len(grid); self.k = k
        n = self.n
        assert all(len(r) == n for r in grid)
        self.regs = sorted(set("".join(grid)))
        assert len(self.regs) == n, f"{len(self.regs)} regions for n={n}"
        self.cells = [(r, c) for r in range(n) for c in range(n)]
        self._g = {}
        for x in self.cells:
            for gid in self.gids(x):
                self._g.setdefault(gid, set()).add(x)
        self.all_gids = [('row', i) for i in range(n)] + [('col', i) for i in range(n)] + [('reg', R) for R in self.regs]

    def col(self, x):
        return self.g[x[0]][x[1]]

    def gids(self, x):
        return (('row', x[0]), ('col', x[1]), ('reg', self.col(x)))

    def gcells(self, gid):
        return self._g[gid]

    @staticmethod
    def touch(a, b):
        return a != b and abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1

    def nbrs(self, x):
        r, c = x
        return [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                if (dr or dc) and 0 <= r + dr < self.n and 0 <= c + dc < self.n]

    def count_solutions(self, limit=2, cand=None, placed=()):
        """Row by row: choose k non-touching columns per row. Respects cand (allowed cells) and placed."""
        n, k, g = self.n, self.k, self.g
        allowed = set(cand) | set(placed) if cand is not None else set(self.cells)
        must = set(placed)
        sols = []
        rowopts = []
        for r in range(n):
            opts = []
            for cs in itertools.combinations(range(n), k):
                if any(b - a < 2 for a, b in zip(cs, cs[1:])): continue
                if any((r, c) not in allowed for c in cs): continue
                if any(m[0] == r and m[1] not in cs for m in must): continue
                opts.append(cs)
            rowopts.append(opts)
        # region cells per row remaining, for pruning
        def rec(r, cc, rc, prev, acc):
            if len(sols) >= limit: return
            if r == n:
                if all(v == k for v in cc) and all(v == k for v in rc.values()):
                    sols.append([tuple(a) for a in acc])
                return
            rows_left = n - r
            for v in cc:
                if k - v > (rows_left + 1) // 2: return
            for cs in rowopts[r]:
                if any(abs(a - b) <= 1 for a in cs for b in prev): continue
                if any(cc[c] >= k for c in cs): continue
                nr = dict(rc); bad = False
                for c in cs:
                    R = g[r][c]; nr[R] = nr.get(R, 0) + 1
                    if nr[R] > k: bad = True; break
                if bad: continue
                ncc = list(cc)
                for c in cs: ncc[c] += 1
                acc.append(cs); rec(r + 1, ncc, nr, cs, acc); acc.pop()
        rec(0, [0] * n, {}, (), [])
        return sols

    def solution_cells(self):
        s = self.count_solutions(2)
        assert len(s) == 1, f"{len(s)} solutions"
        return {(r, c) for r, cs in enumerate(s[0]) for c in cs}


class State:
    def __init__(self, b, cand=None, placed=None):
        self.b = b
        self.cand = set(cand) if cand is not None else set(b.cells)
        self.placed = set(placed) if placed else set()

    def copy(self):
        return State(self.b, self.cand, self.placed)

    def cnt(self, gid):
        return len(self.placed & self.b.gcells(gid))

    def need(self, gid):
        return self.b.k - self.cnt(gid)

    def open(self, gid):
        return self.cand & self.b.gcells(gid)

    def blocked_by(self, x):
        """Cells a star on x would give an X to (neighbours + rest of completed groups), within cand."""
        out = set(y for y in self.b.nbrs(x) if y in self.cand)
        for gid in self.b.gids(x):
            if self.need(gid) == 1:
                out |= self.open(gid) - {x}
        return out

    def place(self, x):
        assert x in self.cand, x
        self.placed.add(x); self.cand.discard(x)
        for y in self.b.nbrs(x): self.cand.discard(y)
        for gid in self.b.gids(x):
            if self.need(gid) <= 0:
                self.cand -= self.b.gcells(gid)

    def groups(self):
        """(gid, open cells, need) for every group still needing stars."""
        out = []
        for gid in self.b.all_gids:
            nd = self.need(gid)
            if nd > 0: out.append((gid, self.open(gid), nd))
        return out

    def caps(self):
        return {gid: self.need(gid) for gid in self.b.all_gids}

    def broken(self):
        for gid in self.b.all_gids:
            if self.need(gid) < 0: return True
        for a in self.placed:
            for y in self.b.nbrs(a):
                if y in self.placed: return True
        for gid, s, nd in self.groups():
            if capacity(self, s, nd) < nd: return True
        return False

    def solved(self):
        return len(self.placed) == self.b.n * self.b.k and not self.broken()


# ---- capacity -------------------------------------------------------------
def run_bound(cols):
    """Max non-touching stars in one line, given sorted positions."""
    t = 0; last = -9
    for c in sorted(cols):
        if c - last >= 2: t += 1; last = c
    return t


def capacity(st, cells, target=None, use_caps=True, cap_only=None):
    """Exact max number of non-touching stars in `cells`, each row/col/region holding at most its need
    (use_caps=False: only the touching rule; cap_only = a set of group ids: only those hold at most their
    need, the others are free). Stops early once `target` is reached."""
    b = st.b
    cells = sorted(cells)
    if not cells: return 0
    caps = dict(st.caps()) if use_caps else None
    if caps is not None and cap_only is not None:
        caps = {g: (v if g in cap_only else b.n * b.k) for g, v in caps.items()}
    m = len(cells)
    # per index: suffix bound by rows
    best = [0]
    chosen = set()

    class Done(Exception): pass

    def bound(i):
        rows = {}
        for x in cells[i:]:
            rows.setdefault(x[0], []).append(x[1])
        t = 0
        for r, cs in rows.items():
            rb = run_bound(cs)
            if caps is not None: rb = min(rb, max(caps[('row', r)], 0))
            t += rb
        return t

    def rec(i, cnt):
        if cnt > best[0]:
            best[0] = cnt
            if target is not None and cnt >= target: raise Done
        if i == m: return
        if cnt + bound(i) <= best[0]: return
        x = cells[i]
        ok = not any(y in chosen for y in b.nbrs(x))
        if ok and caps is not None:
            ok = all(caps[g] > 0 for g in b.gids(x))
        if ok:
            chosen.add(x)
            if caps is not None:
                for g in b.gids(x): caps[g] -= 1
            rec(i + 1, cnt + 1)
            if caps is not None:
                for g in b.gids(x): caps[g] += 1
            chosen.discard(x)
        rec(i + 1, cnt)

    try:
        rec(0, 0)
    except Done:
        pass
    return best[0]


def fits(st, cells, need, use_caps=True, cap_only=None):
    return capacity(st, cells, target=need, use_caps=use_caps, cap_only=cap_only) >= need


# ---- 2x2 tilings ----------------------------------------------------------
def boxes_of(x, n):
    r, c = x
    for r0 in (r - 1, r):
        for c0 in (c - 1, c):
            if 0 <= r0 < n - 1 and 0 <= c0 < n - 1:
                yield (r0, c0)


def box_cells(bx):
    r0, c0 = bx
    return {(r0, c0), (r0, c0 + 1), (r0 + 1, c0), (r0 + 1, c0 + 1)}


def tilings(cells, n, S, limit=50):
    """All ways to split `cells` into at most S pieces, each inside one 2x2 box (so at most 1 star each).
    Returns list of lists of frozensets. Edge cells allow 1x1/1x2 pieces via boxes too."""
    cells = frozenset(cells)
    out = []

    def rec(left, pieces):
        if len(out) >= limit: return
        if not left:
            out.append(list(pieces)); return
        if len(pieces) >= S: return
        x = min(left)
        seen = set()
        bxs = list(boxes_of(x, n)) or [None]
        for bx in bxs:
            p = frozenset(left & box_cells(bx)) if bx else frozenset({x})
            # x is the smallest cell left, so the piece must contain x
            if x not in p or p in seen: continue
            seen.add(p)
            rec(left - p, pieces + [p])
    rec(cells, [])
    return out


# ---- rules ----------------------------------------------------------------
def g_lines(kind, idx):
    return ('row', idx) if kind == 'row' else ('col', idx)


def rule_single(st):
    for gid, s, nd in st.groups():
        if len(s) == nd:
            x = min(s)
            return dict(tech='single', place=x, group=gid, key=set(s), need=nd)
    return None


def rule_forced(st):
    """A group whose capacity equals its need, tiled into `need` one-star pieces, one of them a single cell."""
    n = st.b.n
    for gid, s, nd in sorted(st.groups(), key=lambda t: len(t[1])):
        if len(s) > 4 * nd + 2: continue
        for T in tilings(s, n, nd):
            if len(T) != nd: continue
            for p in T:
                if len(p) == 1:
                    x = next(iter(p))
                    return dict(tech='forced', place=x, group=gid, key=set(s), tiling=T, need=nd)
    return None


def pressure_kind(st, gid, rest, nd):
    """Why `rest` (a group's open cells but one) can't hold `nd` stars (Boaz, 2026-12-07):
    'touching' = touching alone (a plain forced star the tiling missed), 'one' = the need of one other group
    is enough (e.g. a region that needs 1 lies inside the line: simple counting), 'several' = it takes the
    needs of several groups together (forecasting). Returns (kind, the one group or None)."""
    if not fits(st, rest, nd, use_caps=False): return 'touching', None
    others = sorted({g for x in rest for g in st.b.gids(x)} - {gid})
    for h in others:
        if not fits(st, rest, nd, cap_only={h, gid}): return 'one', h
    return 'several', None


def rule_forced_pressure(st, kind=None):
    """Ch 6a: a group can only reach its need if x is a star, counting the room left in the lines
    and regions its cells lie in (pressure), not only touching. Each step says what makes the pressure
    (`pressure`: 'touching', 'one' + `by`, or 'several'; see pressure_kind). kind='simple': only steps whose
    pressure is touching or one group; kind='several': only those that need several groups; None: any."""
    for gid, s, nd in sorted(st.groups(), key=lambda t: len(t[1])):
        for x in sorted(s):
            if not fits(st, s - {x}, nd):
                pk, h = pressure_kind(st, gid, s - {x}, nd)
                if kind == 'simple' and pk == 'several': continue
                if kind == 'several' and pk != 'several': continue
                return dict(tech='forcedpressure', place=x, group=gid, key=set(s), need=nd, pressure=pk, by=h)
    return None


def _exclusion_for(st, x, use_caps):
    """Return (gid, open_before, open_after, need_after) of the smallest group a star on x would break."""
    t = st.copy(); t.place(x)
    best = None
    for gid, s, nd in st.groups():
        nd2 = t.need(gid)
        if nd2 <= 0: continue
        s2 = t.open(gid)
        if not fits(t, s2, nd2, use_caps=use_caps):
            if best is None or len(s) < len(best[1]):
                best = (gid, s, s2, nd2)
    return best


# Order in which test-star rules (exclusion, squeeze/finned) and the what-if try cells.
# 'reading' (default; the book, its figures and the Part 5 builder use it): row by row.
# 'smallest' (mode 2, Boaz 2026-11-27): cells of the smallest open group (fewest open cells) first.
TEST_ORDER = 'reading'


def test_cells(st):
    if TEST_ORDER == 'reading':
        return sorted(st.cand)
    b = st.b
    def size(x):
        return min((len(st.open(g)) for g in b.gids(x) if st.need(g) > 0), default=b.n * b.n)
    return sorted(st.cand, key=lambda x: (size(x), x))


def rule_exclusion(st):
    """Ch 4 / 5 / 6a. A star on x leaves a group unable to hold its need.
    Pure (only touching, ch 4 or ch 5 if x lies in the region) is tried before pressured (ch 6a)."""
    b = st.b
    best = None
    for x in test_cells(st):
        r = _exclusion_for(st, x, use_caps=False)
        if r:
            gid, s, s2, nd2 = r
            # did completing a group (not just touching) remove cells from gid?
            t = st.copy(); t.place(x)
            via_complete = (s - {x} - set(b.nbrs(x))) & (s - t.cand)
            tech = 'exclusion'
            if gid[0] == 'reg' and x in s: tech = 'shape'
            if via_complete: tech = 'pressured'
            cand = (0 if tech != 'pressured' else 1, len(s), dict(tech=tech, dead={x}, killer=x, group=gid,
                                                                   key=set(s), left=set(s2), need=nd2))
            if best is None or cand[:2] < best[:2]: best = cand
    if best and best[0] == 0: return best[2]
    for x in test_cells(st):
        r = _exclusion_for(st, x, use_caps=True)
        if r:
            gid, s, s2, nd2 = r
            c = (1, len(s), dict(tech='pressured', dead={x}, killer=x, group=gid, key=set(s), left=set(s2), need=nd2))
            if best is None or c[:2] < best[:2]: best = c
    return best[2] if best else None


def _proj(cells, kind, b):
    if kind == 'row': return {('row', x[0]) for x in cells}
    if kind == 'col': return {('col', x[1]) for x in cells}
    return {('reg', b.col(x)) for x in cells}


def too_few(st, groups_of_kind, maxm=3):
    """Find m >= 2 same-kind groups whose open cells lie in other-kind groups with smaller total need.
    Returns (groups, lines, need_g, need_l) or None."""
    b = st.b
    for m in range(2, maxm + 1):
        for combo in itertools.combinations(groups_of_kind, m):
            u = set().union(*[s for _, s, _ in combo])
            ng = sum(nd for _, _, nd in combo)
            kind = combo[0][0][0]
            for k2 in KINDS:
                if k2 == kind: continue
                L = _proj(u, k2, b)
                nl = sum(st.need(g) for g in L)
                if nl < ng:
                    return [g for g, _, _ in combo], sorted(L, key=str), ng, nl
    return None


def rule_squeeze(st, finned=False):
    """Ch 6b (m=2) / ch 8.4 (m>=3): a star on x would push some groups into lines that can't hold them."""
    b = st.b
    for x in test_cells(st):
        t = st.copy(); t.place(x)
        G = t.groups()
        for kind in KINDS:
            gk = [(g, s, nd) for g, s, nd in G if g[0] == kind]
            r = too_few(t, gk, maxm=3 if finned else 2)
            if r and (len(r[0]) >= 3) == finned:
                return dict(tech='finned' if finned else 'squeeze', dead={x}, killer=x, groups=r[0], lines=r[1],
                            need_g=r[2], need_l=r[3], key=set().union(*[t.open(g) for g in r[0]]))
    return None


def _free(st, kind):
    return [i for i in range(st.b.n) if st.need(g_lines(kind, i)) > 0]


def rule_counting(st, maxN=4, which=('nblock', 'lineblock', 'leftover')):
    """Ch 8 (N-block), 9 (line-block), 10 (leftover), all with needs instead of k."""
    b = st.b
    regs = [R for R in b.regs if st.need(('reg', R)) > 0]
    for N in range(1, maxN + 1):
        for kind, other in (('row', 'col'), ('col', 'row')):
            idx = 0 if kind == 'row' else 1
            for L in itertools.combinations(_free(st, kind), N):
                Lg = [g_lines(kind, i) for i in L]
                cells = {x for x in st.cand if x[idx] in L}
                needL = sum(st.need(g) for g in Lg)
                touched = {b.col(x) for x in cells}
                inside = {R for R in touched if all(x[idx] in L for x in st.open(('reg', R)))}
                needT = sum(st.need(('reg', R)) for R in touched)
                needI = sum(st.need(('reg', R)) for R in inside)
                if 'nblock' in which:
                    if needT == needL:
                        dead = {x for x in st.cand if b.col(x) in touched and x[idx] not in L}
                        if dead:
                            return dict(tech='nblock1', N=N, lines=(kind, L), regs=sorted(touched), dead=dead, key=cells,
                                        need=needL)
                    if needI == needL:
                        dead = {x for x in cells if b.col(x) not in inside}
                        if dead:
                            return dict(tech='nblock2', N=N, lines=(kind, L), regs=sorted(inside), dead=dead,
                                        key={x for x in cells if b.col(x) in inside}, need=needL)
                if 'lineblock' in which and N > 1:
                    O = {x[1 - idx] for x in cells}
                    needO = sum(st.need(g_lines(other, j)) for j in O)
                    if needO == needL:
                        dead = {x for x in st.cand if x[1 - idx] in O and x[idx] not in L}
                        if dead:
                            return dict(tech='lineblock', N=N, lines=(kind, L), other=(other, sorted(O)), dead=dead,
                                        key=cells, need=needL)
                if 'leftover' in which and inside and needI < needL:
                    rest = {x for x in cells if b.col(x) not in inside}
                    left = needL - needI
                    O = {x[1 - idx] for x in rest}
                    needO = sum(st.need(g_lines(other, j)) for j in O)
                    if needO == left:
                        dead = {x for x in st.cand if x[1 - idx] in O and x[idx] not in L}
                        if dead:
                            return dict(tech='leftover', N=N, lines=(kind, L), inside=sorted(inside), left=left,
                                        other=(other, sorted(O)), dead=dead, key=rest, need=needL)
    return None


def rule_shapeblock(st, maxN=2):
    """Ch 8.3: N lines whose open cells split into exactly (total need) one-star pieces.
    Every piece holds exactly one star: a 1-cell piece is a star; a cell outside the piece that touches
    every cell of it gets an X."""
    b = st.b; n = b.n
    for N in range(1, maxN + 1):
        for kind in ('row', 'col'):
            idx = 0 if kind == 'row' else 1
            fr = _free(st, kind)
            for L in itertools.combinations(fr, N):
                if N == 2 and L[1] - L[0] != 1: continue
                cells = {x for x in st.cand if x[idx] in L}
                S = sum(st.need(g_lines(kind, i)) for i in L)
                for T in tilings(cells, n, S):
                    if len(T) != S: continue
                    for p in T:
                        if len(p) == 1 and N >= 1:
                            x = next(iter(p))
                            return dict(tech='shapeblock', place=x, lines=(kind, L), tiling=T, key=cells, need=S)
                    dead = set()
                    for p in T:
                        for y in st.cand - p:
                            if all(b.touch(y, z) for z in p): dead.add(y)
                    if dead:
                        return dict(tech='shapeblock', dead=dead, lines=(kind, L), tiling=T, key=cells, need=S)
    return None


def rule_frame(st, maxtot=4):
    """Ch 11: a rows + b cols; regions fully inside with total need = total need of the lines."""
    b = st.b
    fr, fc = _free(st, 'row'), _free(st, 'col')
    regs = [R for R in b.regs if st.need(('reg', R)) > 0]
    for tot in range(2, maxtot + 1):
        for a in range(1, tot):
            for R in itertools.combinations(fr, a):
                for C in itertools.combinations(fc, tot - a):
                    on = lambda x: x[0] in R or x[1] in C
                    cells = {x for x in st.cand if on(x)}
                    needL = sum(st.need(('row', i)) for i in R) + sum(st.need(('col', j)) for j in C)
                    inside = [Q for Q in regs if st.open(('reg', Q)) and all(on(x) for x in st.open(('reg', Q)))]
                    if sum(st.need(('reg', Q)) for Q in inside) == needL:
                        dead = {x for x in cells if (x[0] in R and x[1] in C) or b.col(x) not in inside}
                        if dead:
                            return dict(tech='frame', rows=R, cols=C, inside=inside, dead=dead,
                                        key={x for x in cells if b.col(x) in inside}, need=needL)
    return None


def rule_crosscount(st, maxl=3):
    """Ch 11a: a rows + b cols. Lines need N stars, a star on a crossing counts twice.
    Regions fully inside need f; regions whose open cells all lie on crossings need m and count twice.
    If N == f + m, every star in the lines belongs to those regions, and the other regions'
    stars sit off the crossings."""
    b = st.b
    fr, fc = _free(st, 'row'), _free(st, 'col')
    regs = [R for R in b.regs if st.need(('reg', R)) > 0]
    for tot in range(2, 2 * maxl + 1):
        for a in range(1, min(maxl, tot - 1) + 1):
            if tot - a > maxl or tot - a < 1: continue
            for R in itertools.combinations(fr, a):
                for C in itertools.combinations(fc, tot - a):
                    on = lambda x: x[0] in R or x[1] in C
                    cr = lambda x: x[0] in R and x[1] in C
                    N = sum(st.need(('row', i)) for i in R) + sum(st.need(('col', j)) for j in C)
                    F = [Q for Q in regs if st.open(('reg', Q)) and all(on(x) for x in st.open(('reg', Q)))]
                    forced = [Q for Q in F if all(cr(x) for x in st.open(('reg', Q)))]
                    if not forced: continue
                    f = sum(st.need(('reg', Q)) for Q in F); m = sum(st.need(('reg', Q)) for Q in forced)
                    if N == f + m:
                        dead = {x for x in st.cand if on(x) and (b.col(x) not in F or (cr(x) and b.col(x) not in forced))}
                        if dead:
                            return dict(tech='crosscount', rows=R, cols=C, inside=F, forced=forced, dead=dead,
                                        key={x for x in st.cand if on(x) and b.col(x) in F}, need=N)
    return None


def rule_revleft(st, maxN=3):
    """Ch 10a: N lines whose open cells lie in regions that need more than the lines.
    The extra stars lie outside the lines; if those outside cells sit in lines needing exactly
    that many, those lines are filled by them."""
    b = st.b
    for kind in ('row', 'col'):
        idx = 0 if kind == 'row' else 1
        fr = _free(st, kind)
        for N in range(1, maxN + 1):
            for L in itertools.combinations(fr, N):
                cells = {x for x in st.cand if x[idx] in L}
                regs = {b.col(x) for x in cells}
                S = sum(st.need(g_lines(kind, i)) for i in L)
                Q = sum(st.need(('reg', R)) for R in regs)
                if Q <= S: continue
                out = {x for x in st.cand if b.col(x) in regs and x[idx] not in L}
                for k2, f in (('row', lambda y: y[0]), ('col', lambda y: y[1])):
                    vals = {f(y) for y in out}
                    nM = sum(st.need(g_lines(k2, v)) for v in vals)
                    if nM == Q - S:
                        dead = {x for x in st.cand if f(x) in vals and x not in out}
                        if dead:
                            return dict(tech='revleft', lines=(kind, L), regs=sorted(regs), out=out,
                                        other=(k2, sorted(vals)), extra=Q - S, dead=dead, key=cells, need=S)
    return None


def rule_leftover_group(st, maxN=3):
    """Ch 10, leftover as a group: N lines need S; regions with all their open cells inside need R < S.
    The lines' other open cells must hold S - R: a cell whose star leaves them less room gets an X."""
    b = st.b
    for kind in ('row', 'col'):
        idx = 0 if kind == 'row' else 1
        fr = _free(st, kind)
        for N in range(1, maxN + 1):
            for L in itertools.combinations(fr, N):
                cells = {x for x in st.cand if x[idx] in L}
                S = sum(st.need(g_lines(kind, i)) for i in L)
                enc = sorted(R for R in {b.col(x) for x in cells}
                             if all(y[idx] in L for y in st.open(('reg', R))))
                Rn = sum(st.need(('reg', R)) for R in enc)
                if not enc or Rn >= S: continue
                rest = {x for x in cells if b.col(x) not in enc}
                need = S - Rn
                for x in sorted(rest):
                    t = st.copy(); t.place(x)
                    if 1 + capacity(t, rest & t.cand, target=need - 1, use_caps=False) < need:
                        return dict(tech='leftovergroup', dead={x}, killer=x, lines=(kind, L), regs=enc,
                                    inside=enc, left=need, key=rest, need=S)
    return None


def whatif(st, maxk=3):
    """Ch 13 fallback: a test star that breaks the board within maxk single/forced steps."""
    best = None
    for x in test_cells(st):
        t = st.copy(); t.place(x); chain = []
        while not t.broken() and len(chain) < maxk:
            s = find_step(t, only={'single', 'forced'})
            if not s: break
            chain.append(s); apply(t, s)
        if t.broken() and (best is None or len(chain) < len(best[1])):
            best = (x, chain)
            if not chain: break
    if best is None: return None
    return dict(tech='whatif', dead={best[0]}, killer=best[0], chain=best[1])


ORDER = ['single', 'forced', 'inline', 'exclusion', 'squeeze', 'counting', 'shapeblock', 'finned', 'frame']


def _pieces_of(b, cells):
    """Split cells into pieces: sets of cells joined by touching (8 neighbours)."""
    left, out = set(cells), []
    while left:
        x = left.pop(); comp, todo = {x}, [x]
        while todo:
            y = todo.pop()
            for z in b.nbrs(y):
                if z in left: left.discard(z); comp.add(z); todo.append(z)
        out.append(comp)
    return out


def rule_surepiece(st, any_piece=True):
    """Sure piece (Boaz, 2026-11-27): no test star. A group with need s splits its open cells into
    pieces (cells joined by touching). If the other pieces can hold at most s - 1 stars (touching only),
    piece P must hold a star, so every open cell outside P that touches all of P gets an X.
    Smallest piece first. Used by mode 2 before the test-star rules (exclusion, 6a, 6b, 8b)."""
    b = st.b; best = None
    for gid, op, need in st.groups():
        for P in _pieces_of(b, op):
            if need - capacity(st, op - P, use_caps=False) < 1: continue
            dead = {x for x in st.cand - P if all(b.touch(x, p) for p in P)}
            if dead:
                c = (len(P), len(op), dict(tech='surepiece', dead=dead, group=gid, key=set(P), need=need))
                if best is None or c[:2] < best[:2]: best = c
    if best or not any_piece: return best[2] if best else None
    # Any piece (Boaz's Board 8, 2026-11-28): the cells that x touches form piece T of the group; if the
    # rest of the group holds at most need - 1 (touching only), T must hold a star and x gets an X.
    for gid, op, need in st.groups():
        if need <= 0: continue
        for x in st.cand - set(op):
            T = {p for p in op if b.touch(x, p)}
            if T and capacity(st, set(op) - T, use_caps=False) < need:
                c = (len(T), len(op), dict(tech='surepiece', dead={x}, group=gid, key=T, need=need))
                if best is None or c[:2] < best[:2]: best = c
    return best[2] if best else None


def _exact_stars(st, cells, n):
    """cells must hold exactly n stars: n cells, none touching -> the first of them is a star."""
    if n > 0 and len(cells) == n and all(not st.b.touch(a, c) for a in cells for c in cells if a != c):
        return min(cells)
    return None


def rule_roomcount(st, maxN=4):
    """Counting with room (N-block, ch 8; Boaz's Board 8, 2026-11-28). N rows (or columns) need S stars.
    Each region touching them can put at most mx = min(need, room inside) and at least
    mn = need - room outside into them. If the mx's add up to S, every region puts exactly mx inside:
    a region with mx = need gets X's outside. If the mn's add up to S, every region puts exactly mn
    inside: a region with mn = 0 gets X's inside. Either way, a part (inside or outside) that must hold
    exactly as many stars as it has non-touching cells gets a star."""
    b = st.b
    for N in range(1, maxN + 1):
        for kind in ('row', 'col'):
            idx = 0 if kind == 'row' else 1
            for L in itertools.combinations(_free(st, kind), N):
                cells = {x for x in st.cand if x[idx] in L}
                S = sum(st.need(g_lines(kind, i)) for i in L)
                T = sorted({b.col(x) for x in cells})
                info = {}
                for R in T:
                    o = st.open(('reg', R)); nd = st.need(('reg', R))
                    ins = {x for x in o if x[idx] in L}; out = set(o) - ins
                    info[R] = (nd, ins, out, min(nd, capacity(st, ins, target=nd)),
                               max(0, nd - capacity(st, out, target=nd)))
                for which, pos in (('max', 3), ('min', 4)):
                    if sum(v[pos] for v in info.values()) != S: continue
                    cnt = {R: v[pos] for R, v in info.items()}
                    if which == 'max':
                        dead = {x for R, v in info.items() if v[3] == v[0] for x in v[2]}
                    else:
                        dead = {x for R, v in info.items() if v[4] == 0 for x in v[1]}
                    if dead:
                        return dict(tech='roomcount', which=which, lines=(kind, list(L)), regs=T, count=cnt,
                                    dead=dead, key=cells, need=S)
                    for R, (nd, ins, out, mx, mn) in info.items():
                        x = _exact_stars(st, ins, cnt[R]) or _exact_stars(st, out, nd - cnt[R])
                        if x:
                            return dict(tech='roomcount', which=which, lines=(kind, list(L)), regs=T, count=cnt,
                                        place=x, group=('reg', R), key=cells, need=S)
    return None


def find_step(st, only=None):
    use = lambda t: only is None or t in only
    if use('single'):
        s = rule_single(st)
        if s: return s
    if use('forced'):
        s = rule_forced(st)
        if s: return s
    if use('inline'):
        s = rule_counting(st, maxN=1, which=('nblock',))
        if s:
            s['tech'] = 'lineinregion' if s['tech'] == 'nblock1' else 'regioninline'
            return s
    if use('exclusion'):
        s = rule_exclusion(st)
        if s: return s
    if use('forcedpressure'):
        s = rule_forced_pressure(st)
        if s: return s
    if use('squeeze'):
        s = rule_squeeze(st)
        if s: return s
    if use('counting'):
        s = rule_counting(st, which=('nblock',))
        if s: return s
    if use('shapeblock'):
        s = rule_shapeblock(st)
        if s: return s
    if use('finned'):
        s = rule_squeeze(st, finned=True)
        if s: return s
    if use('counting'):
        s = rule_counting(st, which=('lineblock', 'leftover'))
        if s: return s
    if use('leftovergroup'):
        s = rule_leftover_group(st)
        if s: return s
    if use('frame'):
        s = rule_frame(st)
        if s: return s
    if use('revleft'):
        s = rule_revleft(st)
        if s: return s
    if use('crosscount'):
        s = rule_crosscount(st)
        if s: return s
    return None


def apply(st, step):
    if 'place' in step: st.place(step['place'])
    else: st.cand -= step['dead']


def run(st, limit=None):
    steps = 0
    while len(st.placed) < st.b.n * st.b.k:
        if st.broken(): return False
        if limit is not None and steps >= limit: return None
        s = find_step(st)
        if s is None: return None
        apply(st, s); steps += 1
    return False if st.broken() else True


def either_or(st, depth=3):
    """Ch 13: a group with exactly two ways; follow each for up to `depth` steps."""
    for gid, s, nd in st.groups():
        if len(s) > nd + 1 or len(s) < 2: continue
        opts = [x for x in sorted(s)]
        outs = []
        for x in opts:
            t = st.copy(); t.place(x)
            outs.append((x, t, run(t, limit=depth)))
        bad = [x for x, t, r in outs if r is False]
        if bad:
            return dict(tech='eitheror', group=gid, key=set(s), dead={bad[0]}, broken=bad[0])
    return None


def solve_log(b, use_either=True):
    st = State(b); log = []
    while len(st.placed) < b.n * b.k:
        if st.broken(): return False, log
        s = find_step(st)
        if s is None and use_either: s = either_or(st)
        if s is None and use_either: s = whatif(st)
        if s is None: return None, log
        log.append((st.copy(), s)); apply(st, s)
    return (not st.broken()), log


# ---- generator ------------------------------------------------------------
def random_solution(n, k, rng):
    for _ in range(20000):
        rows = []; cc = [0] * n; prev = ()
        ok = True
        for r in range(n):
            opts = [cs for cs in itertools.combinations(range(n), k)
                    if all(b - a >= 2 for a, b in zip(cs, cs[1:]))
                    and not any(abs(a - p) <= 1 for a in cs for p in prev)
                    and all(cc[c] < k for c in cs)
                    and all(k - cc[c] - (1 if c in cs else 0) <= (n - r - 1 + 1) // 2 for c in range(n))]
            if not opts: ok = False; break
            cs = rng.choice(opts); rows.append(cs); prev = cs
            for c in cs: cc[c] += 1
        if ok and all(v == k for v in cc):
            return [(r, c) for r, cs in enumerate(rows) for c in cs]
    return None


def _connected(lab, L, n):
    cells = [(r, c) for r in range(n) for c in range(n) if lab[r][c] == L]
    if not cells: return False
    seen = {cells[0]}; stck = [cells[0]]
    while stck:
        r, c = stck.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            y = (r + dr, c + dc)
            if 0 <= y[0] < n and 0 <= y[1] < n and y not in seen and lab[y[0]][y[1]] == L:
                seen.add(y); stck.append(y)
    return len(seen) == len(cells)


def grow_regions(n, k, sol, rng):
    """Pair up solution stars (k per region) by nearness, connect them, then grow."""
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:n]
    stars = list(sol); rng.shuffle(stars)
    lab = [[None] * n for _ in range(n)]
    # greedy grouping into k-sets by distance
    groups = []
    left = set(stars)
    while left:
        a = min(left); left.discard(a); grp = [a]
        while len(grp) < k:
            bst = min(left, key=lambda y: abs(y[0] - a[0]) + abs(y[1] - a[1]) + rng.random())
            left.discard(bst); grp.append(bst)
        groups.append(grp)
    for L, grp in zip(letters, groups):
        a = grp[0]
        for bb in grp[1:]:
            # L-path from a to bb avoiding other stars
            r, c = a
            path = []
            while (r, c) != bb:
                if r != bb[0] and (c == bb[1] or rng.random() < 0.5): r += 1 if bb[0] > r else -1
                else: c += 1 if bb[1] > c else -1
                path.append((r, c))
            for y in [a] + path:
                if lab[y[0]][y[1]] is None and (y in grp or y not in sol): lab[y[0]][y[1]] = L
        for y in grp: lab[y[0]][y[1]] = L
    for L in letters:
        if not _connected(lab, L, n): return None
    empty = sum(1 for r in range(n) for c in range(n) if lab[r][c] is None)
    while empty:
        L = rng.choice(letters)
        cells = [(r, c) for r in range(n) for c in range(n) if lab[r][c] == L]
        nb = [(r + dr, c + dc) for r, c in cells for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= r + dr < n and 0 <= c + dc < n and lab[r + dr][c + dc] is None]
        if not nb: continue
        r, c = rng.choice(nb); lab[r][c] = L; empty -= 1
    return ["".join(row) for row in lab]


def generate(n, k, rng, tries=200, iters=200):
    """Random unique k★ board (connected regions, k solution stars each)."""
    for _ in range(tries):
        sol = random_solution(n, k, rng)
        if not sol: continue
        g = grow_regions(n, k, set(sol), rng)
        if not g: continue
        g = [list(r) for r in g]
        S = set(sol)
        for _ in range(iters):
            b = Board(["".join(r) for r in g], k)
            sols = b.count_solutions(2)
            ss = [{(r, c) for r, cs in enumerate(s) for c in cs} for s in sols]
            if len(ss) == 1 and ss[0] == S: return b
            alt = [s for s in ss if s != S]
            if not alt: break
            cells = list(alt[0] - S); rng.shuffle(cells)
            done = False
            for r, c in cells:
                old = g[r][c]
                nbs = list({g[r + dr][c + dc] for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                            if 0 <= r + dr < n and 0 <= c + dc < n and g[r + dr][c + dc] != old})
                rng.shuffle(nbs)
                for L in nbs:
                    g[r][c] = L
                    if _connected(g, old, n): done = True; break
                    g[r][c] = old
                if done: break
            if not done: break
    return None
