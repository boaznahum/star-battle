"""Our named levels (Boaz, 2026-12-07), fitted to the r/starbattle puzzle maker's ratings (data/site_boards.json).

A = the steps of the mode a run that are beyond the basic rules (single, forced, region in one line, line in
one region): sure part and every counting rule. Mode a tries the basic rules first, then sure part, then counting.

  Easy    mode a solves it, A = 0
  Medium  mode a, A = 1-4
  Tricky  mode a, A = 5-9
  Hard    mode a with A >= 10, or it needs test stars (mode b)
  Expert  it needs a what-if (mode c), or no logic mode solves it (level d)

Fit on 2026-12-07: 9 of the 10 rated boards (miss: Crumpet Blast 6x6 1-star, site Medium, ours Hard: mode b).
The thresholds come from 9x9-11x11 boards; recheck them on other sizes.
"""
import _sb
import mode2

BASIC = {'single', 'forced', 'regioninline', 'lineinregion'}
NAMES = ['Easy', 'Medium', 'Tricky', 'Hard', 'Expert']
A_LIMITS = [(0, 'Easy'), (4, 'Medium'), (9, 'Tricky')]   # A <= limit -> name; above the last -> Hard


def advanced_steps(steps):
    """A: steps (from mode2's step list) whose rule is not a basic rule."""
    return sum(1 for _, s in steps if s['tech'] not in BASIC)


def name_for(mode, A=None):
    """Level name from our mode (a/b/c/d) and, for mode a, A."""
    if mode == 'a':
        for lim, nm in A_LIMITS:
            if A <= lim: return nm
        return 'Hard'
    return 'Hard' if mode == 'b' else 'Expert'


def category(grid, k, modes='abc'):
    """(name, mode, A, run) for a board from the empty position; run = mode2's result for the solving mode."""
    for L in modes:
        r = mode2.run_mode(grid, k, L, log=None)
        if r['status'] == 'solved':
            A = advanced_steps(r['steps']) if L == 'a' else None
            return name_for(L, A), L, A, r
    return 'Expert', 'd', None, None


if __name__ == '__main__':
    # python3 levels.py ROW1,ROW2,... K   -> the board's level
    import sys
    g, k = sys.argv[1].split(','), int(sys.argv[2])
    nm, L, A, _ = category(g, k)
    print(f"{nm} (mode {L}{f', A = {A}' if A is not None else ''})")
