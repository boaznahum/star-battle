import sys,time,random,pickle; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from collections import Counter
n=int(sys.argv[1]); cnt=int(sys.argv[2]); seed=int(sys.argv[3])
rng=random.Random(seed); ex={}; tot=Counter(); stuck=0; boards=[]
t0=time.time()
while len(boards)<cnt and time.time()-t0<500:
    b=generate(n,2,rng,tries=20,iters=150)
    if not b: continue
    sol=b.solution_cells()
    ok,log=solve_log(b)
    for i,(s0,s) in enumerate(log):
        if 'place' in s: assert s['place'] in sol,(b.g,i,s)
        else: assert not (s['dead']&sol),(b.g,i,s)
        tot[s['tech']]+=1
        ex.setdefault(s['tech'],[]).append((len(boards),i))
    if ok is not True: stuck+=1
    boards.append((b.g,ok,[s['tech'] for _,s in log]))
pickle.dump(dict(boards=boards,ex=ex),open(f'harvest_{n}_{seed}.pkl','wb'))
print(n,len(boards),'boards','stuck',stuck,f'{time.time()-t0:.0f}s'); print(tot)
