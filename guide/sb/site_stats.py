"""Our level vs the r/starbattle puzzle maker's rating (Boaz's goal, 2026-12-06: learn their level system).

Ours = our named level (levels.py: Easy / Medium / Tricky / Hard / Expert), A = its count of steps beyond the basic rules.
Runs mode a, b, c in order from the empty board (first that solves = our level; d = none does) and stores, per
board, in data/site_boards.json:
  level, steps, rules used (tech -> count), hardest rule's level (Beginner / Intermediate / Advanced, from
  build_k.LEVEL), test-star steps (rules that try a star: exclusion, squeeze, ...), what-ifs: how many and the
  depth of each (steps in its chain, mode c allows at most 3), seconds, plus the site's rating and its
  "Hints used: X steps, Y strategies" when known.

Usage (from guide/sb):
  python3 site_stats.py add NAME K GRIDROW1,GRIDROW2,...  --rating Easy [--site-steps 51 --site-strategies 12] [--source TEXT] [--save]
  python3 site_stats.py add NAME --json data/board9.json --rating Hard ... [--save]
  python3 site_stats.py table          markdown table of every stored board (for guide/docs/boards.md)
Without --save the record goes to out/data/site_boards.json (see _sb.data_out); with --save to data/ (commit it).
Each new record is also checked: the grid must have exactly one solution (mode d).
"""
import _sb
import sys, json, os, time, argparse
from collections import Counter
import mode2, solver_bt
from build_k import LEVEL, LEVN, RULE
from levels import name_for, BASIC


def stats(grid, k):
    out = dict(level='d')
    for L in 'abc':
        t = time.time(); r = mode2.run_mode(grid, k, L, log=None); dt = time.time() - t
        out[f'mode_{L}'] = dict(status=r['status'], steps=len(r['steps']), seconds=round(dt, 1))
        if r['status'] == 'solved':
            steps = [s for _, s in r['steps']]
            tech = Counter(s['tech'] + ('+' if s.get('pressure') == 'several' else '') for s in steps)  # forcedpressure+ = several groups
            wi = [len(s.get('chain', ())) for s in steps if s['tech'] == 'whatif']
            out.update(level=L, steps=len(steps), rules=dict(tech.most_common()),
                       hardest=LEVN[max(LEVEL.get(t, 2) for t in tech)],
                       test_star_steps=sum(1 for s in steps if 'killer' in s and s['tech'] != 'whatif'),
                       whatifs=len(wi), whatif_depths=wi, max_whatif_depth=max(wi, default=0))
            break
    return out


def path(save):
    return os.path.join(_sb.DATA, 'site_boards.json') if save else _sb.data_out('site_boards.json')


def load(save):
    p = path(save)
    if os.path.exists(p): return json.load(open(p))
    if not save and os.path.exists(path(True)): return json.load(open(path(True)))
    return {'note': __doc__.split('\n')[0], 'boards': []}


TIERS = {'nblock1': 1, 'nblock2': 1, 'lineblock': 1, 'leftover': 1, 'forcedpressure': 1, 'shapeblock': 2,
         'roomcount': 3, 'frame': 3, 'crosscount': 3, 'forcedpressure+': 4, 'revleft': 4}   # mode2.COUNTING_TIERS
SITE_ORDER = ['Easy', 'Medium', 'Tricky', 'Hard', 'Expert']


def table(d):
    """Rows sorted by the site's rating, then A. Sure part and counting steps (by tier 1-4) are shown raw:
    Boaz, 2026-12-08: collect, don't conclude yet."""
    rows = ["| Board | Size, k | Site rating | Ours | A | Sure part | Counting t1/t2/t3/t4 | Site steps, strategies | Mode | Steps | Test-star steps | What-ifs (depths) | Rules |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    def key(b):
        r = b.get('rating'); A = sum(v for t, v in b.get('rules', {}).items() if t not in BASIC)
        return (SITE_ORDER.index(r) if r in SITE_ORDER else 9, b['level'], A)
    for b in sorted(d['boards'], key=key):
        n = len(b['grid']); ss = b.get('site_steps'); sg = b.get('site_strategies'); R = b.get('rules', {})
        rules = ', '.join(f"{RULE.get(t, t).split(',')[0]} {c}" for t, c in R.items())
        wi = f"{b.get('whatifs', 0)} ({', '.join(map(str, b.get('whatif_depths', [])))})" if b.get('whatifs') else '0'
        A = sum(v for t, v in R.items() if t not in BASIC) if b['level'] == 'a' else None
        ours = name_for(b['level'], A)
        tiers = '/'.join(str(sum(v for t, v in R.items() if TIERS.get(t) == x)) for x in (1, 2, 3, 4)) if R else ''
        rows.append(f"| {b['name']} | {n}×{n}, {b['k']}★ | {b.get('rating') or '?'} | {ours}{'' if ours == b.get('rating') else ' ≠'} | {'' if A is None else A} | "
                    f"{R.get('surepiece', 0) if R else ''} | {tiers} | {f'{ss}, {sg}' if ss else ''} | "
                    f"{b['level']} | {b.get('steps', '')} | {b.get('test_star_steps', '')} | {wi} | {rules} |")
    return "\n".join(rows)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['add', 'table'])
    ap.add_argument('name', nargs='?'); ap.add_argument('k', nargs='?', type=int); ap.add_argument('grid', nargs='?')
    ap.add_argument('--json'); ap.add_argument('--rating'); ap.add_argument('--site-steps', type=int)
    ap.add_argument('--site-strategies', type=int); ap.add_argument('--source', default='')
    ap.add_argument('--save', action='store_true')
    a = ap.parse_args()
    d = load(a.save)
    if a.cmd == 'table': print(table(d)); sys.exit()
    if a.json:
        j = json.load(open(a.json)); grid, k = j['grid'], j['k']
    else:
        grid, k = a.grid.split(','), a.k
    assert len(grid) == len(grid[0]) and len(set(''.join(grid))) == len(grid), 'grid must be n x n with n regions'
    sol = solver_bt.solve(grid, k, max_seconds=300)
    if sol['status'] != 'unique': sys.exit(f"mode d: {sol['status']} (needs exactly one solution)")
    rec = dict(name=a.name, k=k, grid=grid, rating=a.rating, site_steps=a.site_steps,
               site_strategies=a.site_strategies, source=a.source, date=time.strftime('%Y-%m-%d'),
               solution=sorted(map(list, sol['solutions'][0])))
    rec.update(stats(grid, k))
    d['boards'] = [b for b in d['boards'] if b['name'] != a.name] + [rec]
    json.dump(d, open(path(a.save), 'w'), indent=1)
    print(json.dumps({x: rec[x] for x in rec if x not in ('grid', 'solution')}, ensure_ascii=False))
    print(f"saved to {path(a.save)}")
