import sys; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from render_k import draw
from p1draw import G, C
import pickle
b=Board(G,2); ok,log=solve_log(b); sol=b.solution_cells()
O='/home/claude/sb/out/red_'
def real(step, path):
    s0,s=log[step-1]
    xs=[x for x in b.cells if x not in s0.cand and x not in s0.placed]
    new=set(s.get('dead',set())); nc=[]
    if 'place' in s:
        p=s['place']; t=s0.copy(); t.place(p); nc=[p]; new|=(s0.cand-t.cand-{p}); assert p in sol
    for x in new: assert x not in sol
    draw(G,path,cats=sorted(s0.placed),xs=xs,new_xs=sorted(new),new_cats=nc,frames=sorted(s['key']),colors=C,cs=48)
real(21,O+'f4_7.png'); real(20,O+'f4_8.png')
draw(G,O+'f5_3.png',frames=[(0,3),(0,4),(0,5),(4,4),(5,4),(5,5),(6,5)],new_cats=[(0,3),(0,5),(4,4),(6,5)],new_xs=[(0,4),(5,4),(5,5)],colors=C,cs=48)
got=pickle.load(open('ex/picked.pkl','rb'))
g,i,s0,s=got['forced']; bb=Board(g,2)
xs=[x for x in bb.cells if x not in s0.cand and x not in s0.placed]
p=s['place']; t=s0.copy(); t.place(p)
assert p in bb.solution_cells()
draw(g,O+'f4_9.png',cats=sorted(s0.placed),xs=xs,new_cats=[p],new_xs=sorted(s0.cand-t.cand-{p}),frames=sorted(s['key']),cs=48)
print('ok')
