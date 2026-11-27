import sys,pickle; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
f=pickle.load(open('clean.pkl','rb'))
def rc(x): return f"r{x[0]+1}c{x[1]+1}"
for k,v in f.items():
    for j,(g,i,s0,s,extra) in enumerate(v):
        info={kk:vv for kk,vv in s.items() if kk not in('key','dead','out')}
        print(k,j,len(g),'step',i,'open',len(s0.cand),'stars',len(s0.placed),info,'extra',[rc(x) for x in sorted(extra)],'dead',len(s['dead']))
