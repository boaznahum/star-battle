import sys; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from render_k import draw, draw_fragment
from p1draw import G, C
from PIL import Image, ImageDraw
import itertools
b=Board(G,2); ok,log=solve_log(b); sol=b.solution_cells()
O='/home/claude/sb/out/'
def real(step, path, frames=None, test=None, extra_new=()):
    s0,s=log[step-1]
    xs=[x for x in b.cells if x not in s0.cand and x not in s0.placed]
    kw={}
    new=set(s.get('dead',set()))|set(extra_new)
    if test:
        t=s0.copy(); t.place(test)
        kw=dict(what_cats=[test], what_xs=sorted(s0.cand-t.cand-{test}))
        new-= {test}
    for x in new: assert x not in sol
    draw(G,path,cats=sorted(s0.placed),xs=xs,new_xs=sorted(new),frames=sorted(frames if frames is not None else s['key']),colors=C,cs=48,**kw)
# 2.1 what a star blocks (diagram)
draw_fragment(["....."]*5,O+'f2_1.png',cats=[(2,2)],light_xs=[(r,c) for r in (1,2,3) for c in (1,2,3) if (r,c)!=(2,2)],cs=60)
# 2.2 a 2x2 box holds at most one star (diagram): box framed, one star, three light X
draw_fragment(["....","....","...."],O+'f2_2.png',frames=[(0,1),(0,2),(1,1),(1,2)],cats=[(0,1)],light_xs=[(0,2),(1,1),(1,2)],cs=60)
# 2.3 forced star, real: green at step 21
real(21,O+'f2_3.png')
# 2.4 forced star column 2, real: step 20
real(20,O+'f2_4.png')
# 4.1 exclusion diagram: a column needing 1 with two open cells, a cell touching both
draw_fragment(["...","...","..."],O+'f4_1.png',frames=[(1,1),(2,1)],new_xs=[(1,2),(2,2),(1,0),(2,0)],xs=[(0,1)],cs=60)
# 4.2 exclusion real: step 10-11 column 7
real(10,O+'f4_2.png',extra_new=log[10][1]['dead'])
# 5.2 shapes real: start board frames on grey-green and mauve
draw(G,O+'f5_2.png',frames=[(0,3),(0,4),(0,5),(4,4),(5,4),(5,5),(6,5)],cats=[(0,3),(0,5),(4,4),(6,5)],new_xs=[(0,4),(5,4),(5,5)],colors=C,cs=48)
# 5.3 region in one line real: step 9
real(9,O+'f5_3.png')
# 6a.1 pressured real: step 15 test star r8c8
real(15,O+'f6a_1.png',test=(7,7),frames=log[14][1]['left'])
# 8.1 N-block real: step 18
real(18,O+'f8_1.png')
print('ok')
