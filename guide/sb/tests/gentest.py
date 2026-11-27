import sys,time,random; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
rng=random.Random(1)
for n in (8,10):
    t=time.time(); got=0
    for i in range(5):
        b=generate(n,2,rng,tries=30,iters=150)
        if b: got+=1
    print(n,got,'/5',f"{time.time()-t:.1f}s")
