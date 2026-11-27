import sys,pickle,glob,time,random; import _sb
from engine_k import *
rc=lambda x:f"r{x[0]+1}c{x[1]+1}"
def follow(st,x,depth):
    t=st.copy(); t.place(x); seq=[]
    for _ in range(depth):
        if t.broken(): return t,seq,False
        s=find_step(t)
        if not s: break
        seq.append(s); apply(t,s)
    return t,seq,not t.broken()
def scan(g,k=2):
    b=Board(g,k); st=State(b); out=[]
    while len(st.placed)<b.n*b.k:
        if st.broken(): return out
        s=find_step(st)
        if s is None:
            for gid,S,nd in st.groups():
                if nd!=1 or len(S)!=2: continue
                a,c=sorted(S)
                for depth in (1,2,3):
                    ta,sa,oka=follow(st,a,depth); tc,sc_,okc=follow(st,c,depth)
                    if not(oka and okc): break
                    dead=(st.cand-ta.cand-ta.placed)&(st.cand-tc.cand-tc.placed)
                    stars=(ta.placed&tc.placed)-st.placed
                    if dead or stars:
                        out.append(dict(g=g,st=st.copy(),gid=gid,ways=(a,c),depth=depth,dead=dead,stars=stars,sa=sa,sc=sc_)); break
            s=either_or(st) or whatif(st)
            if s is None: return out
        apply(st,s)
    return out
grids=[]
for f in sorted(glob.glob(_sb.DATA + '/harvest_*.pkl')):
    d=pickle.load(open(f,'rb')); grids+=[g for g,_,_ in d['boards']]
t0=time.time(); res=[]
for g in grids:
    res+=scan(g)
    if time.time()-t0>200: break
rng=random.Random(7)
while time.time()-t0<420 and len([r for r in res if len(r['g'])==8])<3:
    b=generate(8,2,rng)
    if b: res+=scan(b.grid if hasattr(b,'grid') else b.g)
for r in res: print(len(r['g']),r['gid'],[rc(x) for x in r['ways']],'depth',r['depth'],'dead',[rc(x) for x in r['dead']],'stars',[rc(x) for x in r['stars']])
pickle.dump(res,open(_sb.data_out('agree.pkl'),'wb')); print(len(res),time.time()-t0)
