import sys, random, time, pickle; sys.path.insert(0,'/home/claude/sb')
from engine_k import *; from pieces import *; from solver_bt import BT
rng=random.Random(int(sys.argv[1])); n=int(sys.argv[2]); k=int(sys.argv[3]); T=float(sys.argv[4])
t0=time.time(); found=[]; nb=0; stuck=0
while time.time()-t0<T:
    g=generate(n,k,rng)
    if not g: continue
    nb+=1
    sol=BT(g.g,k).solve()['solutions'][0]
    st=State(g)
    while len(st.placed)<n*k:
        s=find_step(st)
        if s is None:
            stuck+=1
            p=rule_nblock_pieces(st)
            if p:
                assert not (p['dead']&sol)
                found.append((g.g,k,set(st.placed),set(st.cand),p['how'],p['lines'],p['dead']))
            break
        apply(st,s)
print(f'n={n} k={k}: {nb} boards, {stuck} stuck, pieces unlock {len(found)}', flush=True)
pickle.dump(found,open(f'/home/claude/hunt_{n}_{k}_{sys.argv[1]}.pkl','wb'))
