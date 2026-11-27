import sys; import _sb
from shapes_k import analyse, normalise
def canon(cells):
    forms=[]
    for t in range(8):
        cs=cells
        for _ in range(t%4): cs=[(c,-r) for r,c in cs]
        if t>=4: cs=[(r,-c) for r,c in cs]
        forms.append(tuple(normalise(cs)))
    return min(forms)
def grow(polys):
    out=set()
    for p in polys:
        s=set(p)
        for r,c in p:
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                y=(r+dr,c+dc)
                if y not in s: out.add(canon(list(s|{y})))
    return out
P={1:{((0,0),)}}
for n in range(2,8): P[n]=grow(P[n-1])
print({n:len(v) for n,v in P.items()})
res=[]
for n in (5,6,7):
    for p in sorted(P[n]):
        a=analyse(list(p),3)
        if a['impossible']: continue
        res.append((n,p,a))
print('can hold 3:',{n:sum(1 for x in res if x[0]==n) for n in (5,6,7)})
forced=[x for x in res if x[2]['inside_star']]
print('with forced stars',len(forced),[ (x[0],x[2]['ways']) for x in forced])
withx=[x for x in res if not x[2]['inside_star'] and (x[2]['inside_x'] or x[2]['outside_x'])]
print('others with X',len(withx), 'n6',sum(1 for x in withx if x[0]==6))
import pickle; pickle.dump(res,open(_sb.data_out('k3shapes.pkl'),'wb'))
