import sys,time,pickle,glob,random; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from collections import Counter
R={'nblock':lambda st: rule_counting(st,which=('nblock',)),'lineblock':lambda st: rule_counting(st,which=('lineblock',)),
 'leftover':lambda st: rule_counting(st,which=('leftover',)),'revleft':rule_revleft,'frame':rule_frame,
 'crosscount':rule_crosscount,'shapeblock':rule_shapeblock,'squeeze':rule_squeeze,'finned':lambda st: rule_squeeze(st,finned=True)}
grids=[]
for f in glob.glob('harvest_*.pkl'):
    d=pickle.load(open(f,'rb')); grids+=[g for g,_,_ in d['boards']]
fires=Counter(); tested=Counter(); t0=time.time(); rng=random.Random(2)
for g in grids:
    b=Board(g,2); sol=b.solution_cells(); ok,log=solve_log(b)
    states=[s0 for s0,_ in log]; rng.shuffle(states)
    for s0 in states[:12]:
        for name,fn in R.items():
            s=fn(s0); tested[name]+=1
            if s:
                fires[name]+=1
                if 'place' in s: assert s['place'] in sol,(name,g)
                else: assert not s['dead']&sol,(name,g)
    if time.time()-t0>400: break
print('tested states',tested['nblock'],'fires',dict(fires),f'{time.time()-t0:.0f}s')
