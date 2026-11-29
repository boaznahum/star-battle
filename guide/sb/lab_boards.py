"""Run StarBattleLab (starbattle.org) puzzles through our modes a-d.
Their puzzle files (Main/puzzles/Files/<n>-<k>-<level>.txt in github.com/StarBattleLab/starbattlelab.github.io) hold
one SBN v1 string per line. SBN v1 (their Main/puzzle_handler.js decodeSbn): 2-char size code ('AA' = 10), the star
count, one more char, then the region borders as base-64 chars: 2*n*(n-1) bits, right-aligned; first n*(n-1) bits are
the vertical borders (row by row), the rest the horizontal ones (column by column). Regions = flood fill, numbered in
reading order.
For each board: mode d (solver_bt) must find exactly one solution; then the level = the first of a, b, c that solves
it (every step checked against the solution), else d. Also counts the rules used at the board's level.
Usage: python3 lab_boards.py <file.txt> [first N boards, default 20] [--start S]
Writes out/data/lab_<file>_<S>_<N>.json."""
import sys, json, time, collections; import _sb
from solver_bt import solve
import mode2

ALPHA = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_'
DIMS = {'44': 4, '55': 5, '66': 6, '77': 7, '88': 8, '99': 9, 'AA': 10, 'BB': 11, 'CC': 12, 'DD': 13, 'EE': 14,
        'FF': 15, 'GG': 16, 'HH': 17, 'II': 18, 'JJ': 19, 'KK': 20, 'LL': 21, 'MM': 22, 'NN': 23, 'OO': 24, 'PP': 25}


def decode_sbn1(s):
    """SBN v1 -> (grid as letter strings, k)."""
    n = DIMS[s[:2]]; k = int(s[2]); nb = 2 * n * (n - 1)
    bits = ''.join(format(ALPHA.index(c), '06b') for c in s[4:4 + -(-nb // 6)])[-nb:]
    v, h = bits[:n * (n - 1)], bits[n * (n - 1):]
    g = [[0] * n for _ in range(n)]; rid = 0
    for r0 in range(n):
        for c0 in range(n):
            if g[r0][c0]: continue
            rid += 1; g[r0][c0] = rid; q = [(r0, c0)]
            while q:
                r, c = q.pop(0)
                for (rr, cc, open_) in ((r, c + 1, c < n - 1 and v[r * (n - 1) + c] == '0'),
                                        (r, c - 1, c > 0 and v[r * (n - 1) + c - 1] == '0'),
                                        (r + 1, c, r < n - 1 and h[c * (n - 1) + r] == '0'),
                                        (r - 1, c, r > 0 and h[c * (n - 1) + r - 1] == '0')):
                    if open_ and not g[rr][cc]: g[rr][cc] = rid; q.append((rr, cc))
    assert rid == n, f"{rid} regions, expected {n}"
    return [''.join(chr(64 + x) for x in row) for row in g], k


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    path = args[0]; N = int(args[1]) if len(args) > 1 else 20
    S = int(sys.argv[sys.argv.index('--start') + 1]) if '--start' in sys.argv else 0
    lines = [l.strip() for l in open(path) if l.strip()][S:S + N]
    levels = collections.Counter(); out = []
    for i, sbn in enumerate(lines, S + 1):
        grid, k = decode_sbn1(sbn); t0 = time.time()
        d = solve(grid, k)
        if d['status'] != 'unique':
            print(f"{i}: mode d says {d['status']} — skipped"); out.append(dict(i=i, sbn=sbn, grid=grid, level=None)); continue
        sol = {tuple(x) for x in d['solutions'][0]}
        level, rules, note = 'd', {}, ''
        for L in 'abc':
            r = mode2.run_mode(grid, k, L, solution=sol, log=None)
            if r['status'] == 'wrong': note = f"mode {L}: WRONG step ({r.get('why')})"; break
            if r['status'] == 'solved':
                level = L; rules = dict(collections.Counter(s['tech'] for _, s in r['steps'])); break
        levels[level] += 1
        print(f"{i}: level {level} ({time.time() - t0:.1f}s) {note} {rules}", flush=True)
        out.append(dict(i=i, sbn=sbn, k=k, grid=grid, level=level, rules=rules, note=note,
                        solution=sorted(sol)))
    print('levels:', dict(sorted(levels.items())))
    name = path.rsplit('/', 1)[-1].rsplit('.', 1)[0]
    p = _sb.data_out(f"lab_{name}_{S}_{len(lines)}.json")
    json.dump(dict(source=path, boards=out), open(p, 'w'), indent=1)
    print('wrote', p)
