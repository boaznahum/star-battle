import sys,json; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
G=["PPPAAAGGGG","PPPPGGGSGG","PPPPPPSSGG","PPPPPPSGGG","PPBPMTTGGG","QPBPMMTTTT","QRBPRMYYTT","QRBPRYYYTT","RRRRRRRYTY","RRRRRRYYYY"]
M=json.load(open('m3.json'))
b=Board(G,2); sol=b.solution_cells()
stars={(r,c) for r in range(10) for c in range(10) if M[r][c]=='*'}
xs={(r,c) for r in range(10) for c in range(10) if M[r][c]=='.'}
rc=lambda x:f"r{x[0]+1}c{x[1]+1}"
print('stars ok',stars<=sol,'wrong X',[rc(x) for x in xs&sol])
st=State(b,cand=set(b.cells)-xs-stars,placed=stars)
# make implied blocks explicit
for s in stars:
    for y in b.nbrs(s): st.cand.discard(y)
for gid in b.all_gids:
    if st.need(gid)==0: st.cand-=b.gcells(gid)
print('implied extra X',[rc(x) for x in sorted(set(b.cells)-xs-stars-st.cand)])
for gid,s,nd in st.groups(): print(gid,'need',nd,[rc(x) for x in sorted(s)])
s=find_step(st); print('NEXT',s['tech'],{k:v for k,v in s.items() if k not in('key',)})
if 'killer' in s:
    t=st.copy(); t.place(s['killer']); print('blocks',[rc(y) for y in sorted(st.cand-t.cand-{s['killer']})],'left',[rc(y) for y in sorted(s.get('left',[]))])
sys.path.insert(0,'/home/claude/sb')
from p1draw import C
from render_k import draw
x=(7,7); t=st.copy(); t.place(x)
xs_all=sorted(set(b.cells)-st.cand-st.placed)
draw(G,'/home/claude/b3/tip.png',cats=sorted(st.placed),xs=xs_all,what_cats=[x],what_xs=sorted(st.cand-t.cand-{x}),frames=sorted(st.open(('row',8))),colors=C,cs=48)
