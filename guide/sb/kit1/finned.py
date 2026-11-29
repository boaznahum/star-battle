import sys,itertools; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from engine import *
def finned(st,Ns=(3,4)):
    b=st.b
    G=list(st.groups())
    for x in sorted(st.cand):
        rest=[(gid,{y for y in s if not b.sees(x,y) and y!=x}) for gid,s in G if x not in s]
        bykind={}
        for gid,s in rest: bykind.setdefault(gid[0],[]).append((gid,s))
        for kind,lst in bykind.items():
            for N in Ns:
                for combo in itertools.combinations(lst,N):
                    if any(not s for _,s in combo): continue
                    u=set().union(*[s for _,s in combo])
                    for k2,f in (("row",lambda y:y[0]),("col",lambda y:y[1]),("color",b.col)):
                        if k2==kind: continue
                        v={f(y) for y in u}
                        if len(v)<N:
                            return dict(tech='finned',dead={x},killer=x,groups=[g for g,_ in combo],line=(k2,sorted(v)),N=N)
    return None
