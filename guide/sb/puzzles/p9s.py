"""Part 5, Puzzle 4 = Board 9 "Take the (actual) L" (11x11, 2*; from r/starbattle, https://www.reddit.com/r/starbattle/s/EPBWnsCDne):
solved from the empty board with mode a (27 steps, no test star). Same builder as puzzles/p8s.py.
Builds the step pictures (out/p9s_*.png) and prints the step list in short notation.
Every step is checked against mode d's solution (mode2 and the asserts below)."""
import json, os
import _sb
from build_short import ShortBuilder, cell
from build_k import RULE, LEVEL, LEVN
from engine_k import capacity
from solver_bt import BT
from mode2 import run_mode
from short import sc

d = json.load(open(os.path.join(str(_sb.DATA), 'board9.json')))
names = dict(A='top salmon', B='top green', C='top teal', D='blue', E='top pink', F='lavender', G='peach',
             H='bottom salmon', I='bottom teal', J='bottom pink', K='bottom-right green')
def light(h, f=0.3):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(v + (255 - v) * f) for v in (r, g, b))
cols = dict(d['colors'])   # the app's colors are already light


def lines_txt(kind, L):
    L = [i + 1 for i in L]
    w = 'row' if kind == 'row' else 'column'
    if len(L) == 1: return f"{w} {L[0]}"
    if L == list(range(L[0], L[-1] + 1)): return f"{w}s {L[0]}–{L[-1]}"
    return f"{w}s " + ", ".join(map(str, L))


class Puzzle3(ShortBuilder):
    def __init__(self, grid, k, names, colors):
        from engine_k import Board
        self.b = Board(grid, k); self.k = k; self.names = names; self.C = colors
        r = BT(grid, k).solve(); assert r['status'] == 'unique'
        self.sol = set(r['solutions'][0])
        res = run_mode(grid, k, 'a', solution=self.sol, log=None)
        assert res['status'] == 'solved', res['status']
        self.log = res['steps']

    def text(self, steps):
        s0, s = steps[0]; t = s['tech']
        if t == 'surepiece':
            gid = s['group']; G = self.g(gid, True)
            rest = set(s0.open(gid)) - set(s['key'])
            room = capacity(s0, rest, use_caps=False)
            dead = sorted(s['dead'])
            assert room == s['need'] - 1
            tch = f"{' and '.join('**' + cell(x) + '**' for x in dead)} touch{'es' if len(dead) == 1 else ''} all of it: X."
            if not rest:
                return f"{G} needs {s['need']}, and its open cells are only [{sc(s['key'])}], so they hold that star. {tch}"
            one = len(rest) == 1
            restt = f"its other open cell{'' if one else 's'}, {sc(rest)}, hold{'s' if one else ''} at most {room}"
            return f"{G} needs {s['need']}; {restt}, so the part [{sc(s['key'])}] holds a star. {tch}"
        if t == 'roomcount':
            kind, L = s['lines']; Ls = lines_txt(kind, L)
            cnt = s['count']; word = 'least' if s['which'] == 'min' else 'most'
            parts = " + ".join(f"{self.names[R]} {cnt[R]}" for R in s['regs'] if cnt[R])
            head = f"{Ls[0].upper() + Ls[1:]} need {s['need']}; the {word}s: {parts} = {s['need']}."
            if 'place' in s:
                R = s['group'][1]; nd = s0.need(s['group'])
                return (f"{head} So {self.names[R]} puts exactly {cnt[R]} there, and its other star is on its only open cell "
                        f"outside: **{cell(s['place'])}**.")
            zero = [R for R in s['regs'] if cnt[R] == 0]
            assert word == 'least' and zero
            who = " and ".join(self.names[R] for R in zero)
            return (f"{head} So {who} (least 0) {'has' if len(zero) == 1 else 'have'} no star there: "
                    f"X on {' and '.join('**' + cell(x) + '**' for x in sorted(s['dead']))}.")
        if t == 'shapeblock':
            kind, L = s['lines']; Ls = lines_txt(kind, L)
            pcs = " ".join(f"[{sc(sorted(p))}]" for p in sorted(s['tiling'], key=min))
            head = f"{Ls[0].upper() + Ls[1:]} need {s['need']} and split into {len(s['tiling'])} pieces {pcs}: one star each."
            if 'place' in s:
                return f"{head} The one-cell piece **{cell(s['place'])}** is a star."
            dead = sorted(s['dead'])
            P = [p for p in s['tiling'] if all(self.b.touch(x, c) for x in dead for c in p)][0]
            return f"{head} {', '.join('**' + cell(x) + '**' for x in dead)} touch{'es' if len(dead) == 1 else ''} all of [{sc(sorted(P))}]: X."
        if t == 'forcedpressure':
            gid = s['group']; G = self.g(gid, True)
            others = sorted(set(s0.open(gid)) - {s['place']})
            Rs = {self.b.col(x) for x in others}
            assert len(Rs) == 1; R = Rs.pop(); assert s0.need(('reg', R)) == 1
            return (f"{G} needs {s['need']} in {sc(sorted(s0.open(gid)))}. {sc(others)} are both {self.names[R]}, which needs only 1, "
                    f"so they give at most 1: **{cell(s['place'])}**.")
        return super().text(steps)


B = Puzzle3(d['grid'], d['k'], names, cols)
r = B.build(os.path.join(str(_sb.OUT), 'p9s'), per=7)
print('moves', r['moves'], 'level', r['level'], 'hardest', r['hardest'])
print('used', r['used'])
for p in r['pics']:
    print('---', os.path.basename(p['file']), p['first'], '-', p['last'])
    for i, t, ru, l in p['items']: print(f"**{i}.** {t} *({ru})*")
