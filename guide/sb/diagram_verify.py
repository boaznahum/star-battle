import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw
nm=lambda x:f"r{x[0]+1}c{x[1]+1}"
touch=lambda a,b:a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
def tint(path,cells,cs):
    im=Image.open(path); d=ImageDraw.Draw(im)
    for r,c in cells: d.rectangle([34+c*cs+3,78+r*cs+3,34+c*cs+cs-3,78+r*cs+cs-3],fill="#ffe680")
    im.save(path)
def build(tag,n,k,rows,C,stars,cs,cs2):
    for a,b in itertools.combinations(stars,2): assert not touch(a,b)
    openc=[(r,c) for r in rows for c in C]
    given=[(r,c) for r in rows for c in range(n) if (r,c) not in openc+stars]
    light=set()
    for s in stars:
        for r in range(n):
            for c in range(n):
                if touch(s,(r,c)) or (k==1 and (r==s[0] or c==s[1]) and (r,c)!=s): light.add((r,c))
    light=sorted(light-set(given)-set(openc))
    for x in openc: assert x not in light
    base=sorted(set(given+light))
    extra=[(r,c) for r in range(n) for c in C if (r,c) not in openc+stars+base]
    rneed={r:k-sum(s[0]==r for s in stars) for r in rows}; cneed={c:k-sum(s[1]==c for s in stars) for c in C}
    print(tag,'rows need',sum(rneed.values()),'cols need',sum(cneed.values()))
    assert sum(rneed.values())==sum(cneed.values())
    cand=openc+extra; sols=[]
    for m in range(1,len(C)+3):
      for S in itertools.combinations(cand,m):
        if any(touch(a,b) for a,b in itertools.combinations(list(S)+stars,2)): continue
        if any(sum(s[1]==c for s in S)!=cneed[c] for c in C): continue
        if any(sum(s[0]==r for s in S)!=rneed[r] for r in rows): continue
        if any(sum(s[0]==r for s in list(S)+stars)>k for r in range(n)): continue
        sols.append(S)
    used={x for S in sols for x in S}; assert not used & set(extra)
    for x in extra:
        for r in rows: assert not all(touch(x,y) or (k==1 and (x[0]==y[0] or x[1]==y[1])) for y in openc if y[0]==r), (tag,x)
    print(tag,len(sols),'solutions',[[nm(x) for x in S] for S in sols],'X',len(extra))
    g=["A"*n]*n; col={"A":"#f1f1f1"}
    draw(g,f"{tag}a.png",cats=stars,xs=base,frames=openc,title="Before",colors=col,cs=cs); tint(f"{tag}a.png",extra,cs)
    draw(g,f"{tag}b.png",cats=stars,xs=base,new_xs=extra,frames=openc,title="After",colors=col,cs=cs)
    sp=[]
    for i,S in enumerate(sols):
        p=f"{tag}s{i}.png"
        draw(g,p,cats=stars,new_cats=list(S),xs=base+extra,light_xs=[x for x in openc if x not in S],title=f"Solution {i+1}",colors=col,cs=cs2); sp.append(p)
    A,B=Image.open(f"{tag}a.png"),Image.open(f"{tag}b.png"); S=[Image.open(p) for p in sp]
    W=max(A.width+B.width+20, sum(s.width for s in S)+20*(len(S)-1))
    o=Image.new("RGB",(W,A.height+20+S[0].height),"white")
    o.paste(A,((W-A.width-B.width-20)//2,0)); o.paste(B,((W-A.width-B.width-20)//2+A.width+20,0))
    x=(W-(sum(s.width for s in S)+20*(len(S)-1)))//2
    for s in S: o.paste(s,(x,A.height+20)); x+=s.width+20
    o.save(f"{tag}.png"); print(o.size)
R=lambda r,c:(r-1,c-1)
build("k2",10,2,[0,2],[1,4,7],[R(1,10),R(9,2),R(7,5),R(10,8)],40,28)
build("k1",8,1,[1,4],[2,5],[],44,44)
