"""Generic Part 5 puzzle builder for k-star boards: solve from empty, merge steps, write text, draw pictures."""
import sys, json; import _sb
from engine_k import *
from render_k import draw
from solver_bt import BT

RULE = {'single': 'Single cell, ch 2a', 'forced': 'Forced star, ch 4', 'exclusion': 'Exclusion, ch 3',
        'shape': 'Shapes, ch 5', 'pressured': 'Pressured exclusion, ch 6a',
        'forcedpressure': 'Pressured forced star, ch 6a', 'forcedpressure+': 'Pressured forced star (several groups), ch 6a', 'regioninline': 'Region in one line, ch 5d',
        'lineinregion': 'Line in one region, ch 5d', 'squeeze': 'Squeeze, ch 6b', 'nblock1': 'N-block, ch 8.1',
        'nblock2': 'N-block, ch 8.1', 'shapeblock': 'Shape block, ch 8.3', 'finned': 'Finned N-block, ch 8.4',
        'lineblock': 'Line-block, ch 9', 'leftover': 'Leftover, ch 10', 'revleft': 'Leftover in reverse, ch 10a',
        'frame': 'Frame block, ch 11', 'crosscount': 'Crossing count, ch 11a', 'eitheror': 'Either-or, ch 13',
        'whatif': 'What-if, ch 13', 'leftovergroup': 'Leftover as a group, ch 10',
        'surepiece': 'Sure part, ch 3',
        'roomcount': 'Most and least (N-block), ch 8.2.2'}  # chapter numbers as in the guide, rev 1007
LEVEL = {'single': 0, 'forced': 0, 'exclusion': 0, 'shape': 0, 'regioninline': 0, 'lineinregion': 0,
         'pressured': 1, 'forcedpressure': 1, 'forcedpressure+': 2, 'squeeze': 1, 'nblock1': 1, 'nblock2': 1, 'shapeblock': 1,
         'eitheror': 1, 'whatif': 1, 'finned': 2, 'lineblock': 2, 'leftover': 2, 'revleft': 2, 'frame': 2, 'crosscount': 2,
         'leftovergroup': 2, 'surepiece': 0, 'roomcount': 2}
LEVN = ['Beginner', 'Intermediate', 'Advanced']


def cell(x): return f"row {x[0]+1}, column {x[1]+1}"


def cells_txt(cs):
    cs = sorted(cs)
    rows = {}
    for r, c in cs: rows.setdefault(r, []).append(c)
    cols = {}
    for r, c in cs: cols.setdefault(c, []).append(r)
    def rng(v):
        v = sorted(v); out = []; st = pv = v[0]
        for x in v[1:] + [None]:
            if x is not None and x == pv + 1: pv = x; continue
            if st == pv: out.append(f"{st+1}")
            elif pv == st + 1: out += [f"{st+1}", f"{pv+1}"]
            else: out.append(f"{st+1}–{pv+1}")
            if x is not None: st = pv = x
        return out[0] if len(out) == 1 else ", ".join(out[:-1]) + " and " + out[-1]
    if len(cols) < len(rows):
        parts = [f"column {c+1}, row{'s' if len(v) > 1 else ''} {rng(v)}" for c, v in sorted(cols.items())]
    else:
        parts = [f"row {r+1}, column{'s' if len(v) > 1 else ''} {rng(v)}" for r, v in sorted(rows.items())]
    return "; ".join(parts)


def _rng(v):
    v = sorted(v); out = []; st = pv = v[0]
    for x in v[1:] + [None]:
        if x is not None and x == pv + 1: pv = x; continue
        if st == pv: out.append(f"{st+1}")
        elif pv == st + 1: out += [f"{st+1}", f"{pv+1}"]
        else: out.append(f"{st+1}–{pv+1}")
        if x is not None: st = pv = x
    return out[0] if len(out) == 1 else ", ".join(out[:-1]) + " and " + out[-1]


def in_group(gid, cs):
    """Cells of a group, named without repeating the group's own line."""
    cs = list(cs)
    if gid[0] == 'row' and all(x[0] == gid[1] for x in cs):
        return f"column{'s' if len(cs) > 1 else ''} {_rng([x[1] for x in cs])}"
    if gid[0] == 'col' and all(x[1] == gid[1] for x in cs):
        return f"row{'s' if len(cs) > 1 else ''} {_rng([x[0] for x in cs])}"
    return cells_txt(cs)


class Builder:
    def __init__(self, grid, k, names, colors):
        self.b = Board(grid, k); self.k = k; self.names = names; self.C = colors
        r = BT(grid, k).solve()                  # mode 1: engine_k's solution_cells() is far too slow on 15x15 3*
        assert r['status'] == 'unique', r['status']
        self.sol = set(r['solutions'][0])
        ok, self.log = solve_log(self.b); assert ok is True, ok
        for s0, s in self.log:
            if 'place' in s: assert s['place'] in self.sol
            else: assert not (s['dead'] & self.sol)

    def g(self, gid, cap=False):
        k, v = gid
        t = f"row {v+1}" if k == 'row' else f"column {v+1}" if k == 'col' else self.names[v]
        return t[0].upper() + t[1:] if cap else t

    def stars(self, n): return f"{n} star{'s' if n != 1 else ''}"

    def text(self, steps):
        s0, s = steps[0]; t = s['tech']; b = self.b
        if t in ('single', 'forced'):
            gid = s['group']; G = self.g(gid, True)
            placed = [st['place'] for _, st in steps]
            if t == 'single':
                return (f"{G} needs {self.stars(s['need'])} and has only {'that many open cells' if s['need'] > 1 else 'one open cell'} left: "
                        + " and ".join(f"**{cell(x)}**" for x in placed) + (" gets a star." if len(placed) == 1 else " get a star."))
            T = s['tiling']
            pieces = "; ".join("{" + cells_txt(p) + "}" for p in sorted(T, key=min))
            txt = (f"{G} needs {self.stars(s['need'])}. Its open cells ({in_group(gid, s['key'])}) split into {len(T)} pieces that each fit "
                   f"in one 2×2 box: {pieces}. Each piece holds exactly one star, so the piece with one cell, **{cell(s['place'])}**, gets a star.")
            for s1, st1 in steps[1:]:
                if st1['tech'] == 'single':
                    txt += f" Then {self.g(gid)} has {'one open cell' if st1['need'] == 1 else 'only ' + str(st1['need']) + ' open cells'} left: **{cell(st1['place'])}**."
                else:
                    pcs = "; ".join("{" + cells_txt(p) + "}" for p in sorted(st1['tiling'], key=min))
                    txt += (f" Then {self.g(gid)} needs {self.stars(st1['need'])} more, and its open cells split into {pcs}: "
                            f"**{cell(st1['place'])}** gets a star.")
            return txt
        if t in ('exclusion', 'shape', 'pressured'):
            gid = s['group']; G = self.g(gid, True)
            dead = sorted(set().union(*[st['dead'] for _, st in steps]))
            nd = s0.need(gid)
            lefts = s['left']
            cap = capacity(s0, lefts, use_caps=False) if lefts else 0
            if lefts:
                res = f"it would leave only {in_group(gid, lefts)}, room for {self.stars(cap)} only"
            else:
                res = f"it would block all of them"
            where = in_group(gid, s['key'])
            if len(dead) > 1:
                who = " and ".join(f"**{cell(x)}**" for x in dead)
                who = " or on ".join(f"**{cell(x)}**" for x in dead)
                return (f"{G} needs {self.stars(nd)}, in {where}. A star on {who} would {res[9:]}. "
                        f"{'Both get' if len(dead) == 2 else 'Each gets'} an X.")
            return f"{G} needs {self.stars(nd)}, in {where}. A star on **{cell(dead[0])}** would {res[9:]}. X."
        if t in ('regioninline', 'lineinregion'):
            kind, L = s['lines']; line = f"{'row' if kind == 'row' else 'column'} {L[0]+1}"
            R = s['regs'][0]; nm = self.names[R]
            if t == 'regioninline':
                return (f"{nm[0].upper()+nm[1:]}'s open cells all lie in {line}, and both need {self.stars(s['need'])}. So {line}'s stars are all {nm}'s: "
                        f"the rest of {line} gets an X: {cells_txt(s['dead'])}.")
            return (f"{line[0].upper()+line[1:]}'s open cells are all {nm}, and both need {self.stars(s['need'])}. So {nm}'s stars are all in {line}: "
                    f"{nm}'s other cells get an X: {cells_txt(s['dead'])}.")
        return f"{RULE[t]}: X on {cells_txt(s['dead'])}."

    def moves(self):
        M = []
        for s0, s in self.log:
            t = s['tech']
            if M:
                p0, p = M[-1][-1]; pt = M[-1][0][1]['tech']
                same = p.get('group') == s.get('group') and s.get('group') is not None
                if pt == 'forced' and t in ('forced', 'single') and same and 'place' in s:
                    M[-1].append((s0, s)); continue
                if pt in ('exclusion', 'shape', 'pressured') and t == pt and same:
                    M[-1].append((s0, s)); continue
            M.append([(s0, s)])
        return M

    def build(self, out, per=6):
        M = self.moves()
        draw(self.b.g, out + '_start.png', colors=self.C, cs=44)
        pics = []; doneX = set(); stars = []
        for a in range(0, len(M), per):
            ch = M[a:a + per]; nums = []; light = set(); items = []
            for i, mv in enumerate(ch, a + 1):
                rules = sorted({RULE[s['tech']] for _, s in mv})
                items.append((i, self.text(mv), "; ".join(rules), max(LEVEL[s['tech']] for _, s in mv)))
                for s0, s in mv:
                    if 'place' in s:
                        t = s0.copy(); t.place(s['place']); nums.append((s['place'], i, 'cat'))
                        light |= s0.cand - t.cand - {s['place']}
                    else:
                        for x in s['dead']: nums.append((x, i, 'x'))
            newx = {x for x, _, kk in nums if kk == 'x'}; light -= newx
            f = f"{out}_{len(pics)+1}.png"
            draw(self.b.g, f, colors=self.C, cats=stars, xs=sorted(doneX), new_xs=sorted(light - doneX), numbered=nums, cs=44)
            doneX |= newx | light; stars += [x for x, _, kk in nums if kk == 'cat']
            pics.append(dict(file=f, first=a + 1, last=a + len(ch), items=items))
        assert set(stars) == self.sol
        draw(self.b.g, out + '_solved.png', colors=self.C, cats=sorted(self.sol), cs=44)
        hard = max(LEVEL[s['tech']] for _, s in self.log)
        hardest = sorted({RULE[s['tech']] for _, s in self.log if LEVEL[s['tech']] == hard})
        used = sorted({RULE[s['tech']] for _, s in self.log}, key=lambda r: r.split('ch ')[1])
        return dict(moves=len(M), pics=pics, level=LEVN[hard], hardest=hardest, used=used)
