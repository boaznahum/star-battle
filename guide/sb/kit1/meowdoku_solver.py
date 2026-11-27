"""Meowdoku logic checker.

How to use (for Claude in a new session):
1. Transcribe the screenshot into GRID: one string per row, one letter per color region.
2. Fill X (crossed-out cells, 1-based {row: [cols]}) and CATS (placed cats, 1-based (row, col)).
3. Run: python3 meowdoku_solver.py
It prints human-style deductions (kill-all, squeeze, singles, N-block, line-block, leftover cat), then
either-or results when stuck, then the unique solution (to verify the user's X's are correct).
Give the user only the simplest next step, never the full solution unless asked.
"""
from itertools import combinations

GRID = """
GVVVOOOTTL
VVRVOTTTTL
""".split()
X = {}        # e.g. {1: [2, 3], 4: [6]}
CATS = []     # e.g. [(1, 1), (2, 10)]

n = len(GRID)
REG = sorted(set("".join(GRID)))
col = lambda x: GRID[x[0]][x[1]]


def sees(a, b):
    return (a[0] == b[0] or a[1] == b[1] or col(a) == col(b)
            or (abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1))


def groups(cand, placed):
    pr, pc, pg = {p[0] for p in placed}, {p[1] for p in placed}, {col(p) for p in placed}
    out = []
    for i in range(n):
        if i not in pr: out.append((f"row {i+1}", {x for x in cand if x[0] == i}))
        if i not in pc: out.append((f"col {i+1}", {x for x in cand if x[1] == i}))
    for R in REG:
        if R not in pg: out.append((f"color {R}", {x for x in cand if col(x) == R}))
    return out


def place(x, cand, placed):
    placed.add(x)
    for y in list(cand):
        if y == x or sees(x, y): cand.discard(y)


def squeezed(x, G):
    """Squeeze: a cat on x leaves two groups of the same kind (two colors, two rows or two
    columns) whose remaining open cells all lie in a single row, column or color.
    Both groups would need their cat in that one line: impossible. Returns a reason or None."""
    rest = [(name, {y for y in s if y != x and not sees(x, y)}) for name, s in G if x not in s]
    for (a, sa), (b, sb) in combinations(rest, 2):
        if a.split()[0] != b.split()[0] or not sa or not sb:
            continue
        u = sa | sb
        for kind, f in (("row", lambda y: y[0] + 1), ("col", lambda y: y[1] + 1), ("color", col)):
            v = {f(y) for y in u}
            if len(v) == 1:
                return f"{a} and {b} would both be left in {kind} {v.pop()}"
    return None


def step(cand, placed, log=True):
    """One human-style deduction. Returns True if progress was made."""
    G = groups(cand, placed)
    for name, s in G:                                   # single cell
        if len(s) == 1:
            x = next(iter(s)); place(x, cand, placed)
            if log: print(f"PLACE row {x[0]+1}, col {x[1]+1} ({col(x)}): only cell left in {name}")
            return True
    for name, s in G:                                   # kill-all
        for x in list(cand):
            if s and x not in s and all(sees(x, y) for y in s):
                cand.discard(x)
                if log: print(f"DEAD row {x[0]+1}, col {x[1]+1}: would kill all of {name}")
                return True
    for x in sorted(cand):                              # squeeze
        why = squeezed(x, G)
        if why:
            cand.discard(x)
            if log: print(f"SQUEEZE row {x[0]+1}, col {x[1]+1}: {why}")
            return True
    for N in range(1, 5):                               # N-block, line-block, leftover cat
        for idx, oth, kind, okind in ((0, 1, "rows", "cols"), (1, 0, "cols", "rows")):
            done = {p[idx] for p in placed}
            free = [i for i in range(n) if i not in done]
            for L in combinations(free, N):
                cells = {x for x in cand if x[idx] in L}
                regs = {col(x) for x in cells}
                inside = {R for R in regs if all(x[idx] in L for x in cand if col(x) == R)}
                if len(regs) == N:
                    el = {x for x in cand if col(x) in regs and x[idx] not in L}
                    if el:
                        cand -= el
                        if log: print(f"N-BLOCK {kind} {[i+1 for i in L]} hold only {sorted(regs)}: {len(el)} cells dead elsewhere")
                        return True
                if len(inside) == N:
                    el = {x for x in cells if col(x) not in inside}
                    if el:
                        cand -= el
                        if log: print(f"N-BLOCK {sorted(inside)} fully inside {kind} {[i+1 for i in L]}: {len(el)} other cells dead")
                        return True
                lines = {x[oth] for x in cells}         # line-block: colors ignored
                if len(lines) == N:
                    el = {x for x in cand if x[oth] in lines and x[idx] not in L}
                    if el:
                        cand -= el
                        if log: print(f"LINE-BLOCK {kind} {[i+1 for i in L]} open only in {okind} {[i+1 for i in sorted(lines)]}: {len(el)} cells dead")
                        return True
                K = N - len(inside)
                if 0 < K < N:
                    left = {x for x in cells if col(x) not in inside}
                    lines = {x[oth] for x in left}
                    if len(lines) == K:
                        el = {x for x in cand if x[oth] in lines and x[idx] not in L}
                        if el:
                            cand -= el
                            if log: print(f"LEFTOVER {kind} {[i+1 for i in L]} (inside {sorted(inside)}) need {K} cats in {okind} {[i+1 for i in sorted(lines)]}: {len(el)} cells dead")
                            return True
    return False


def run(cand, placed, log=True, limit=None):
    steps = 0
    while len(placed) < n:
        if limit is not None and steps >= limit:
            return None
        steps += 1
        if any(not s for _, s in groups(cand, placed)):
            return False
        if not step(cand, placed, log):
            return None
    return True


def either_or(cand, placed, limit=3):
    print(f"\nEITHER-OR (groups with 2 cells, max {limit} forced steps per case):")
    for name, s in groups(cand, placed):
        if len(s) != 2: continue
        results = []
        for x in s:
            c2, p2 = set(cand), set(placed)
            place(x, c2, p2)
            ok = run(c2, p2, log=False, limit=limit)
            results.append(None if ok is False else c2 | p2)
        alive = [r for r in results if r is not None]
        agree = set(cand) - set().union(*alive) if alive else set()
        if agree:
            cells = ", ".join(f"r{a+1}c{b+1}" for a, b in sorted(agree))
            print(f"  {name} {[f'r{a+1}c{b+1}' for a, b in s]}: broken cases={2-len(alive)}; dead in all cases: {cells}")


def solve():
    sols = []
    def rec(r, cols, regs, prev):
        if r == n: sols.append([c + 1 for c in prev]); return
        for c in range(n):
            if c in cols or GRID[r][c] in regs or (prev and abs(prev[-1] - c) <= 1): continue
            rec(r + 1, cols | {c}, regs | {GRID[r][c]}, prev + [c])
    rec(0, set(), set(), [])
    return sols


if __name__ == "__main__":
    cand = {(r, c) for r in range(n) for c in range(n) if c + 1 not in X.get(r + 1, [])}
    placed = set()
    for r, c in CATS: place((r - 1, c - 1), cand, placed)
    res = run(cand, placed)
    print("SOLVED" if res else ("CONTRADICTION: check for a wrong X" if res is False else "STUCK"))
    if res is None: either_or(cand, placed)
    sols = solve()
    print("\nSolution (col per row):", sols)
    if sols:
        wrong = [f"r{r}c{c}" for r, c in enumerate(sols[0], 1) if c in X.get(r, [])]
        if wrong: print("WRONG X on solution cells:", wrong)
