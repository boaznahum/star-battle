"""Modes a, b, c (Boaz's names, 2026-11-28): solve with the guide's rules, every step checked against mode d (solver_bt).
  mode a: rules without a test star       run_mode(grid, k, 'a', ...)  = run(..., tests=False)
  mode b: plus the one-look test stars    run_mode(grid, k, 'b', ...)  = run(...)
  mode c: plus a what-if of <= 3 steps    run_mode(grid, k, 'c', ...)  = run(..., whatif=3)
(Old names: mode 1.5, mode 2, mode 3; mode d = solver_bt = old mode 1.)


run(grid, k, solution=None, placed=(), xs=(), max_steps=None, log=print, tests_last=True, tests=True, whatif=0, order='smallest')
  order:      cells for test stars and what-ifs: 'smallest' = cells of the smallest open group first (Boaz,
              2026-11-27); 'reading' = row by row (the book's order)
  whatif:     > 0 = 'mode 3': when no rule applies, use the last resort (ch 13): a test star that breaks the
              board within `whatif` single/forced steps gets an X (engine_k.whatif; slow on 15x15)
  tests:      False = 'mode 2 without tests': only rules without a test star; stops (status 'stuck') where only
              a test-star rule (exclusion, 6a, 6b, 8b, leftover as a group) would help
  tests_last: rules without a test star (sure piece, all counting rules) before the test-star rules
              (Boaz, 2026-11-27); False = the old book order of engine_k.find_step
  -> dict(status, steps, state, seconds)
  status: 'solved'  - the rules alone finished the board (Logic-only)
          'stuck'   - no guide rule applies; `state` is the stuck position (for mode 3 / rule hunting)
          'wrong'   - a rule made a step that disagrees with the solution (a bug in that rule)
          'limit'   - max_steps reached
  steps: [(state_before, step)] as engine_k makes them
Every step is checked against the solution from mode 1 (solver_bt) when one is given.
Start from the empty board, or from Boaz's position with placed= (stars) and xs= (X's).
"""
import sys, time
import _sb
from engine_k import Board, State, find_step, apply, rule_surepiece, rule_roomcount, rule_forced_pressure, whatif as engine_whatif

NO_TEST = {'forcedpressure', 'counting', 'shapeblock', 'frame', 'revleft', 'crosscount'}   # find_step groups without a test star
COUNTING_TIERS = [['counting', 'pressure-simple'], ['shapeblock'], ['roomcount', 'frame', 'crosscount'], ['pressure-several', 'revleft']]


def counting(st):
    """Rules without a test star beyond sure part, easiest tier first (Boaz, 2026-12-07):
    1 simple counting (N-block, line-block, leftover, pressured forced star by one group) · 2 pieces as groups
    (shape block) · 3 most and least, frame block, crossing count · 4 forcing / forecasting (pressured forced
    star by several groups, leftover in reverse)."""
    for tier in COUNTING_TIERS:
        for g in tier:
            if g == 'roomcount': s = rule_roomcount(st)
            elif g.startswith('pressure-'): s = rule_forced_pressure(st, kind=g.split('-')[1])
            else: s = find_step(st, only={g})
            if s: return s
    return None


def run(grid, k, solution=None, placed=(), xs=(), max_steps=None, log=print, tests_last=True, tests=True, whatif=0, order='smallest'):
    import engine_k
    old_order, engine_k.TEST_ORDER = engine_k.TEST_ORDER, order
    try:
        return _run(grid, k, solution, placed, xs, max_steps, log, tests_last, tests, whatif)
    finally:
        engine_k.TEST_ORDER = old_order


def _run(grid, k, solution, placed, xs, max_steps, log, tests_last, tests, whatif):
    b = Board(grid, k)
    st = State(b)
    for x in placed: st.place(x)
    st.cand -= set(xs)
    steps = []; t0 = time.time()
    while len(st.placed) < b.n * b.k:
        if st.broken():
            return dict(status='wrong', steps=steps, state=st, seconds=time.time() - t0, why='position broken')
        if max_steps is not None and len(steps) >= max_steps:
            return dict(status='limit', steps=steps, state=st, seconds=time.time() - t0)
        # ch 2-12 only. Boaz's order (2026-11-27): every rule without a test star first, test stars last:
        #   single, forced, region in one line -> sure part -> counting -> test-star rules (exclusion 3/5/6a,
        #   squeeze 6b, finned 8.4, leftover as a group 10).
        # Counting by difficulty tier (Boaz, 2026-12-07): see counting() and COUNTING_TIERS.
        # tests_last=False: the old book order (find_step alone, no sure piece).
        if not tests:
            s = (find_step(st, only={'single', 'forced', 'inline'}) or rule_surepiece(st) or counting(st))
        elif tests_last:
            s = (find_step(st, only={'single', 'forced', 'inline'}) or rule_surepiece(st) or counting(st)
                 or find_step(st))
        else:
            s = find_step(st)
        if s is None and whatif:
            s = engine_whatif(st, maxk=whatif)
        if s is None:
            return dict(status='stuck', steps=steps, state=st, seconds=time.time() - t0)
        if solution is not None:
            bad = (s['place'] not in solution) if 'place' in s else bool(s['dead'] & solution)
            if bad:
                return dict(status='wrong', steps=steps + [(st.copy(), s)], state=st, seconds=time.time() - t0,
                            why=f"rule {s['tech']} disagrees with the solution")
        steps.append((st.copy(), s)); apply(st, s)
        if log: log(f"step {len(steps)}: {s['tech']} ({time.time() - t0:.0f}s)")
    return dict(status='solved', steps=steps, state=st, seconds=time.time() - t0)


def report(steps, names=None):
    """One line per step: number, rule and chapter, what it placed or X'd, and the group or lines it used."""
    from build_k import RULE
    from short import sc
    def gname(g):
        if g is None: return ''
        k, v = g
        return f"row {v+1}" if k == 'row' else f"column {v+1}" if k == 'col' else (names or {}).get(v, f"region {v}")
    out = []
    for i, (s0, s) in enumerate(steps, 1):
        if s['tech'] == 'whatif':
            ch = ' → '.join(sc([c['place']]) for c in s['chain'] if 'place' in c)
            out.append(f"{i}. What-if, ch 13: X {sc(s['dead'])} — a star on {sc([s['killer']])}{' → ' + ch if ch else ''} breaks the board"); continue
        what = f"star {sc([s['place']])}" if 'place' in s else f"X {sc(s['dead'])}"
        where = ''
        if s.get('group') is not None: where = gname(s['group'])
        elif 'lines' in s:
            L = s['lines']
            if len(L) == 2 and L[0] in ('row', 'col') and not isinstance(L[1], int):   # (kind, [line numbers])
                kind, L = L; where = f"{'rows' if kind == 'row' else 'columns'} {', '.join(str(i + 1) for i in L)}"
            else:                                                                   # [group ids] (squeeze, finned)
                where = ', '.join(gname(g) for g in L)
            if s.get('regs'): where += ' / ' + ', '.join(gname(('reg', R)) for R in s['regs'])
        elif 'rows' in s: where = f"rows {[i + 1 for i in s['rows']]} + columns {[j + 1 for j in s['cols']]}"
        if s['tech'] == 'surepiece': where += f" (piece [{sc(s['key'])}] must hold a star)"
        if 'killer' in s and 'place' not in s: where += f" (a star on {sc([s['killer']])} would break it)" if where else ''
        out.append(f"{i}. {RULE.get(s['tech'], s['tech'])}: {what} — {where}")
    return out


MODES = {'a': dict(tests=False), 'b': {}, 'c': dict(whatif=3)}


def run_mode(grid, k, mode, **kw):
    """Run mode 'a', 'b' or 'c' (see the top of this file). Same keywords as run()."""
    return run(grid, k, **MODES[mode], **kw)
