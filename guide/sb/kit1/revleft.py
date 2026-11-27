import sys,itertools; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from engine import *
def revleft(st,maxN=3):
    b=st.b; n=b.n
    for idx,oth in ((0,1),(1,0)):
        done={p[idx] for p in st.placed}; free=[i for i in range(n) if i not in done]
        for N in range(1,maxN+1):
            for L in itertools.combinations(free,N):
                cells={x for x in st.cand if x[idx] in L}
                regs={b.col(x) for x in cells}; K=len(regs)
                if K<=N: continue
                out={x for x in st.cand if b.col(x) in regs and x[idx] not in L}
                for k2,f in ((0,lambda y:y[0]),(1,lambda y:y[1])):
                    vals={f(y) for y in out}
                    if len(vals)==K-N:
                        dead={x for x in st.cand if f(x) in vals and x not in out}
                        if dead: return dict(tech='revleft',lines=(idx,L),colors=sorted(regs),out=out,vals=(k2,sorted(vals)),dead=dead)
    return None
