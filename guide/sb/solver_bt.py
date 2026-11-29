"""Mode 1: fast backtracking solver for k-star Star Battle.

solve(grid, k, limit=2) -> dict(status, solutions, nodes, seconds)
  status: 'none' (no solution), 'unique', 'multiple' (found `limit` solutions)
  solutions: list of sets of (r, c) star cells, 0-based

Logic used between guesses (only the basics):
  - a star gives X to its 8 neighbours; a group with all its stars gives X to its other cells
  - a group with exactly as many open cells as it still needs: all of them are stars
  - a group with fewer open cells than it needs, or a line whose open cells can't hold
    its need without touching: dead end
Guess: in the group with the fewest open cells (relative to its need), its first open cell is
tried as a star, then as an X.
Cells are bits of a Python int (bit r*n+c), so a whole group is one mask.
"""
import time


class BT:
    def __init__(self, grid, k):
        self.n = n = len(grid); self.k = k
        assert all(len(r) == n for r in grid)
        regs = sorted(set("".join(grid)))
        assert len(regs) == n, f"{len(regs)} regions for n={n}"
        self.grid = grid
        bit = lambda r, c: 1 << (r * n + c)
        self.gmask = []        # group masks: rows, cols, regions
        self.kind = []         # 'row' / 'col' / 'reg'
        for r in range(n):
            self.gmask.append(sum(bit(r, c) for c in range(n))); self.kind.append('row')
        for c in range(n):
            self.gmask.append(sum(bit(r, c) for r in range(n))); self.kind.append('col')
        for R in regs:
            self.gmask.append(sum(bit(r, c) for r in range(n) for c in range(n) if grid[r][c] == R)); self.kind.append('reg')
        self.G = len(self.gmask)
        self.cellgroups = [None] * (n * n)
        self.nbr = [0] * (n * n)
        for r in range(n):
            for c in range(n):
                i = r * n + c
                self.cellgroups[i] = (r, n + c, 2 * n + regs.index(grid[r][c]))
                m = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if (dr or dc) and 0 <= r + dr < n and 0 <= c + dc < n:
                            m |= bit(r + dr, c + dc)
                self.nbr[i] = m

    def line_room(self, g, open_):
        """Most non-touching stars in the open cells of line g (a row or a column)."""
        n = self.n
        m = open_ & self.gmask[g]
        cnt = 0; last = -9
        while m:
            low = m & -m; i = low.bit_length() - 1; m ^= low
            pos = i % n if self.kind[g] == 'row' else i // n
            if pos - last >= 2: cnt += 1; last = pos
        return cnt

    def place(self, i, open_, stars, need):
        """Put a star on cell i. Returns (open, stars, need) or None if that breaks a group."""
        b = 1 << i
        if not open_ & b: return None
        stars |= b
        open_ &= ~b & ~self.nbr[i]
        need = list(need)
        for g in self.cellgroups[i]:
            need[g] -= 1
            if need[g] < 0: return None
            if need[g] == 0: open_ &= ~self.gmask[g]
        return open_, stars, need

    def propagate(self, open_, stars, need):
        changed = True
        while changed:
            changed = False
            for g in range(self.G):
                nd = need[g]
                if nd == 0: continue
                m = open_ & self.gmask[g]
                o = bin(m).count('1')
                if o < nd: return None
                if self.kind[g] != 'reg' and self.line_room(g, open_) < nd: return None
                if o == nd:   # every open cell is a star
                    while m:
                        low = m & -m; i = low.bit_length() - 1; m ^= low
                        r = self.place(i, open_, stars, need)
                        if r is None: return None
                        open_, stars, need = r
                    changed = True
        return open_, stars, need

    def choose(self, open_, need):
        best = None
        for g in range(self.G):
            nd = need[g]
            if nd == 0: continue
            o = bin(open_ & self.gmask[g]).count('1')
            key = (o - nd, o)
            if best is None or key < best[0]: best = (key, g)
        g = best[1]
        m = open_ & self.gmask[g]
        return (m & -m).bit_length() - 1

    def solve(self, limit=2, placed=(), xs=(), max_seconds=None):
        n = self.n
        open_ = (1 << (n * n)) - 1
        stars = 0
        need = [self.k] * self.G
        for (r, c) in xs: open_ &= ~(1 << (r * n + c))
        for (r, c) in placed:
            res = self.place(r * n + c, open_, stars, need)
            if res is None: return dict(status='none', solutions=[], nodes=0, seconds=0.0)
            open_, stars, need = res
        sols = []; nodes = [0]; t0 = time.time()

        def rec(open_, stars, need):
            if len(sols) >= limit: return
            if max_seconds and time.time() - t0 > max_seconds: raise TimeoutError
            nodes[0] += 1
            res = self.propagate(open_, stars, need)
            if res is None: return
            open_, stars, need = res
            if not any(need):
                sols.append(stars); return
            i = self.choose(open_, need)
            r = self.place(i, open_, stars, need)
            if r is not None: rec(*r)
            rec(open_ & ~(1 << i), stars, need)

        rec(open_, stars, need)
        out = [{(i // n, i % n) for i in range(n * n) if s >> i & 1} for s in sols]
        status = 'none' if not out else ('unique' if len(out) == 1 else 'multiple')
        return dict(status=status, solutions=out, nodes=nodes[0], seconds=time.time() - t0)

    def check(self, sol):
        """Independent check that a set of stars is a valid solution."""
        n, k = self.n, self.k
        for g in range(self.G):
            if sum(1 for (r, c) in sol if self.gmask[g] >> (r * n + c) & 1) != k: return False
        for (r, c) in sol:
            for (a, b) in sol:
                if (r, c) != (a, b) and abs(r - a) <= 1 and abs(c - b) <= 1: return False
        return True


def solve(grid, k, limit=2, **kw):
    return BT(grid, k).solve(limit=limit, **kw)


if __name__ == '__main__':
    # python3 solver_bt.py <board.json> [k]   (the JSON holds the grid as 'grid' or 'G'; k from the file or the argument)
    import sys, json
    if len(sys.argv) < 2: sys.exit('usage: python3 solver_bt.py <board.json> [k]')
    d = json.load(open(sys.argv[1]))
    grid = d.get('grid') or d.get('G')
    k = int(sys.argv[2]) if len(sys.argv) > 2 else d.get('k')
    if grid is None or k is None: sys.exit("the JSON needs a grid ('grid' or 'G'), and k in the file or as the 2nd argument")
    r = solve(grid, k)
    print(r['status'], r['nodes'], 'nodes', f"{r['seconds']:.2f}s")
