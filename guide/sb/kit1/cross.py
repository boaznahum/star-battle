import sys,itertools,random; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from engine import *
def crosscount(st,maxl=3):
    b=st.b; n=b.n; cand=st.cand
    placedc={b.col(p) for p in st.placed}; pr={p[0] for p in st.placed}; pc={p[1] for p in st.placed}
    cols={b.col(x) for x in cand}-placedc
    cells={k:{x for x in cand if b.col(x)==k} for k in cols}
    R_all=[r for r in range(n) if r not in pr]; C_all=[c for c in range(n) if c not in pc]
    for a in range(1,maxl+1):
      for R in itertools.combinations(R_all,a):
        for bb in range(1,maxl+1):
          for C in itertools.combinations(C_all,bb):
            inl=lambda x:x[0] in R or x[1] in C
            cross=lambda x:x[0] in R and x[1] in C
            forced=[k for k in cols if cells[k] and all(cross(x) for x in cells[k])]
            m=len(forced)
            if m==0: continue
            F=[k for k in cols if cells[k] and all(inl(x) for x in cells[k])]
            if len(F)!=a+bb-m: continue
            dead={x for x in cand if inl(x) and (b.col(x) not in F or (cross(x) and b.col(x) not in forced))}
            if dead: return dict(tech='crosscount',dead=dead,R=R,C=C,forced=forced,F=F)
    return None
