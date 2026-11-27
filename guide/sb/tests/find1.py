import sys, random, pickle
import _sb; sys.path.insert(0, _sb.SB + '/kit1')
from engine import *
def pattern(st):
    b=st.b; out=[]
    G=st.groups()
    if any(len(s)==1 for _,s in G): return []
    # no pure-touch exclusion anywhere (simpler)
    for x in st.cand:
        for gid,s in G:
            if x not in s and s and all(b.touch(x,y) for y in s): return []
    for gid,s in G:
        if gid[0]!='color' or len(s)<4: continue
        if len({y[0] for y in s})==1 or len({y[1] for y in s})==1: continue
        for x in st.cand:
            if x in s or b.col(x)==gid[1]: continue
            if all(b.touch(x,y) or y[0]==x[0] or y[1]==x[1] for y in s):
                byline=[y for y in s if not b.touch(x,y)]
                rows=[y for y in byline if y[0]==x[0]]; cols=[y for y in byline if y[1]==x[1]]
                if rows and cols:
                    out.append((gid,x,sorted(s)))
    return out
rng=random.Random(5); found=[]
for t in range(400):
    n=rng.choice([7,8])
    g=generate_fast(n,rng)
    if not g: continue
    b=g if isinstance(g,Board) else Board(g); g=b.g; stt,log=solve_log(b,use_either=False)
    if not stt: continue
    for st,step in log:
        p=pattern(st)
        if p:
            found.append((g,st.cand,st.placed,p)); break
    if len(found)>=15: break
print(len(found))
for g,c,pl,p in found[:15]: print(len(g),len(pl),p[0][0],p[0][1],len(p[0][2]))
pickle.dump(found,open(_sb.data_out('found1.pkl'),'wb'))
