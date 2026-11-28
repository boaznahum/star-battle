"""Figures 8.3e (least) and 8.3f (most): counting with most and least, Board 8 (10x10, 2*).
Position: Boaz's marks of 2026-11-28 without his 3 wrong X's (r2c2, r4c1, r5c3).
Each claim is checked: the counts, the X's are off mode d's solution, and the rule's numbers."""
import _sb, json, os
from engine_k import Board, State, capacity
from solver_bt import BT
from render_k import draw

d = json.load(open(os.path.join(str(_sb.DATA), 'board8.json')))
g, k = d['grid'], d['k']
sol = BT(g, k).solve()['solutions'][0]
stars = sorted((r, c) for r in range(10) for c in range(10) if d['marks'][r][c] == '*')
xs = sorted((r, c) for r in range(10) for c in range(10) if d['marks'][r][c] == '.' and (r, c) not in sol)
assert len(stars) == 4 and len(xs) == 44 and all(s in sol for s in stars)

st = State(Board(g, k))
for s in stars: st.place(s)
st.cand -= set(xs)


def counts(cols):
    """need of the columns, and per region (least, most) in them"""
    need = sum(st.need(('col', c)) for c in cols)
    out = {}
    for R in sorted({st.b.col(x) for x in st.cand if x[1] in cols}):
        o = set(st.open(('reg', R))); nd = st.need(('reg', R))
        ins = {x for x in o if x[1] in cols}
        out[R] = (max(0, nd - capacity(st, o - ins)), min(nd, capacity(st, ins)))
    return need, out


# Figure 8.3e, least: columns 1-4 need 8; A, B, H enclosed (2 each), E and J least 1, I least 0 -> X r6c4
need, c = counts([0, 1, 2, 3])
assert need == 8
assert {R: v[0] for R, v in c.items()} == {'A': 2, 'B': 2, 'E': 1, 'H': 2, 'I': 0, 'J': 1}, c
inside_I = {x for x in st.open(('reg', 'I')) if x[1] <= 3}
assert inside_I == {(5, 3)} and (5, 3) not in sol
assert {x for x in st.open(('reg', 'E')) if x[1] > 3} == {(7, 4)} and (7, 4) in sol      # teal's other star r8c5
assert {x for x in st.open(('reg', 'J')) if x[1] > 3} == {(9, 4), (9, 5)}
draw(g, os.path.join(str(_sb.OUT), 'fig8_3e_least.png'), cats=stars, xs=xs, new_xs=[(5, 3)],
     frames=[(7, 4), (9, 4), (9, 5)], colors=d['colors'])

# Figure 8.3f, most: columns 7-10 need 5; C most 2, G most 2, I most 1 (r10c7-8 touch) -> X r1c5-6, r2c6
need, c = counts([6, 7, 8, 9])
assert need == 5
assert {R: v[1] for R, v in c.items()} == {'C': 2, 'G': 2, 'I': 1}, c
assert {x for x in st.open(('reg', 'I')) if x[1] >= 6} == {(9, 6), (9, 7)}
dead = {x for x in st.open(('reg', 'C')) if x[1] < 6}
assert dead == {(0, 4), (0, 5), (1, 5)} and not dead & sol
draw(g, os.path.join(str(_sb.OUT), 'fig8_3f_most.png'), cats=stars, xs=xs, new_xs=sorted(dead),
     frames=[(9, 6), (9, 7)], colors=d['colors'])
print('fig_room8: all claims checked')
