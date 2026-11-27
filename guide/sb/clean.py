import sys,time,pickle,glob,random; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from engine_k import _exclusion_for, _free
def simple_dead(st):
    b=st.b; D=set()
    for x in st.cand:
        if _exclusion_for(st,x,True): D.add(x); continue
        t=st.copy(); t.place(x); G=t.groups()
        for kind in KINDS:
            if too_few(t,[(g,s,n) for g,s,n in G if g[0]==kind],maxm=2): D.add(x); break
    # all nblock deductions
    regs=[R for R in b.regs if st.need(('reg',R))>0]
    for N in range(1,5):
        for kind in ('row','col'):
            idx=0 if kind=='row' else 1
            for L in itertools.combinations(_free(st,kind),N):
                cells={x for x in st.cand if x[idx] in L}
                needL=sum(st.need(g_lines(kind,i)) for i in L)
                touched={b.col(x) for x in cells}
                inside={R for R in touched if all(x[idx] in L for x in st.open(('reg',R)))}
                if sum(st.need(('reg',R)) for R in touched)==needL: D|={x for x in st.cand if b.col(x) in touched and x[idx] not in L}
                if sum(st.need(('reg',R)) for R in inside)==needL: D|={x for x in cells if b.col(x) not in inside}
    # shape block, all tilings of 1-2 lines
    for N in (1,2):
        for kind in ('row','col'):
            idx=0 if kind=='row' else 1
            for L in itertools.combinations(_free(st,kind),N):
                if N==2 and L[1]-L[0]!=1: continue
                cells={x for x in st.cand if x[idx] in L}; S=sum(st.need(g_lines(kind,i)) for i in L)
                for T in tilings(cells,b.n,S):
                    if len(T)!=S: continue
                    for p in T:
                        for y in st.cand-p:
                            if all(b.touch(y,z) for z in p): D.add(y)
                        if len(p)==1:
                            x=next(iter(p)); t=st.copy(); t.place(x); D|=st.cand-t.cand-{x}
    return D
R={'lineblock':lambda st: rule_counting(st,which=('lineblock',)),'leftover':lambda st: rule_counting(st,which=('leftover',)),
 'revleft':rule_revleft,'frame':rule_frame,'crosscount':rule_crosscount}
grids=[]
for f in sorted(glob.glob('harvest_*.pkl')):
    d=pickle.load(open(f,'rb')); grids+=[g for g,_,_ in d['boards']]
found={k:[] for k in R}; t0=time.time()
for g in grids:
    b=Board(g,2); ok,log=solve_log(b)
    for i,(s0,_) in enumerate(log):
        for name,fn in R.items():
            if len(found[name])>=4: continue
            s=fn(s0)
            if s:
                extra=s['dead']-simple_dead(s0)
                if extra: found[name].append((g,i,s0,s,extra))
    if all(len(v)>=4 for v in found.values()) or time.time()-t0>450: break
print({k:len(v) for k,v in found.items()},f'{time.time()-t0:.0f}s')
pickle.dump(found,open('clean.pkl','wb'))
