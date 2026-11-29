G=["PPPAAAGGGG",
   "PPPPGGGSGG",
   "PPPPPPSSGG",
   "PPPPPPSGGG",
   "PPBPMTTGGG",
   "QPBPMMTTTT",
   "QRBPRMYYTT",
   "QRBPRYYYTT",
   "RRRRRRRYTY",
   "RRRRRRYYYY"]
n,k=10,2
stars={(1,4),(1,6),(2,8),(4,7),(5,5),(6,1),(7,6),(8,1),(10,2),(10,7)}
X={1:[1,2,3,5,7,8],2:[1,3,4,5,6,7],3:[1,3,6,7,8],4:[1,3,4,5,6,8],5:[1,2,4,6,7,8],
   6:[2,4,5,6,7],7:[1,2,7],8:[2,4,6,7],9:[1,2,3,6,7],10:[1,3,4,6]}
from itertools import combinations
from collections import Counter
assert all(len(r)==n for r in G); print(Counter("".join(G)))
sols=[]
def rec(r,cc,rc,prev,acc):
    if len(sols)>=3: return
    if r==n:
        if all(v==k for v in cc) and all(v==k for v in rc.values()): sols.append(acc[:])
        return
    rows_left=n-r-1
    for cs in combinations(range(n),k):
        if any(b-a<2 for a,b in zip(cs,cs[1:])): continue
        if any(abs(a-b)<=1 for a in cs for b in prev): continue
        if any(cc[c]>=k for c in cs): continue
        nr=dict(rc); bad=False
        for c in cs:
            g=G[r][c]; nr[g]=nr.get(g,0)+1
            if nr[g]>k: bad=True
        if bad: continue
        ncc=list(cc)
        for c in cs: ncc[c]+=1
        if any(k-v>(rows_left+1)//2*1+ (rows_left+1)//2 for v in ncc): pass
        acc.append(cs); rec(r+1,ncc,nr,cs,acc); acc.pop()
rec(0,[0]*n,{},(),[])
print("solutions:",len(sols))
s=sols[0]; S={(r+1,c+1) for r,cs in enumerate(s) for c in cs}
print("placed stars all in solution:",stars<=S, stars-S)
wrong=[(r,c) for r,cs in X.items() for c in cs if (r,c) in S]
print("wrong X:",wrong)
for r in range(n): print("".join("*" if (r+1,c+1) in S else ("." if (r+1,c+1) in stars else G[r][c].lower()) for c in range(n)))
