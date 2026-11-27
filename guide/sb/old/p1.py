import sys, time; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
G=["PPPAAAGGGG","PPPPGGGSGG","PPPPPPSSGG","PPPPPPSGGG","PPBPMTTGGG",
   "QPBPMMTTTT","QRBPRMYYTT","QRBPRYYYTT","RRRRRRRYTY","RRRRRRYYYY"]
b=Board(G,2); t=time.time()
sol=b.solution_cells(); print("unique ok", time.time()-t)
ok,log=solve_log(b)
print("status",ok,len(log), time.time()-t)
from collections import Counter
print(Counter(s['tech'] for _,s in log))
for i,(s0,s) in enumerate(log,1):
    d=s.get('place') or sorted(s['dead'])
    print(i,s['tech'],s.get('group') or s.get('lines') or s.get('groups'),d)
    # sanity
    if 'place' in s: assert s['place'] in sol
    else: assert not (s['dead'] & sol), s
print()
def rc(x): return f"r{x[0]+1}c{x[1]+1}"
for i,(s0,s) in enumerate(log,1):
    t=s['tech']
    if t in('exclusion','pressured','shape'):
        x=s['killer']; t2=s0.copy(); t2.place(x)
        print(i,t,'star',rc(x),'group',s['group'],'need',s0.need(s['group']),'open',[rc(y) for y in sorted(s['key'])],'left',[rc(y) for y in sorted(s['left'])],'needafter',s['need'], 'blocked',[rc(y) for y in sorted(s0.cand-t2.cand-{x})])
    elif t=='forced':
        print(i,t,s['group'],'open',[rc(y) for y in sorted(s['key'])],'tiling',[[rc(y) for y in sorted(p)] for p in s['tiling']],'->',rc(s['place']))
    elif t=='single':
        print(i,t,s['group'],[rc(y) for y in sorted(s['key'])])
    else:
        print(i,t,{k:v for k,v in s.items() if k not in('key',)})
