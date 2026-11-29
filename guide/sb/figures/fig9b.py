import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw
nm=lambda x:f"r{x[0]+1}c{x[1]+1}"
touch=lambda a,b:a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
R=lambda r,c:(r-1,c-1)
n,k=10,2
rows=[0,3,6]; C=[1,4,7]
openc=[R(1,2),R(1,5),R(4,5),R(4,8),R(7,2),R(7,8)]
stars=[R(1,10),R(4,1),R(7,10),R(10,2),R(9,5),R(10,8)]
for a,b in itertools.combinations(stars,2): assert not touch(a,b)
given=[(r,c) for r in rows for c in range(n) if (r,c) not in openc+stars]
light=sorted({(r,c) for s in stars for r in range(n) for c in range(n) if touch(s,(r,c))}-set(given)-set(openc))
for x in openc: assert x not in light
full=[(r,c) for r in range(n) for c in range(n) if (r,c) not in stars and (sum(x[0]==r for x in stars)>=k or sum(x[1]==c for x in stars)>=k)]
base=sorted(set(given+light+[x for x in full if x not in openc]))
extra=[(r,c) for r in range(n) for c in C if (r,c) not in openc+stars+base]
rneed={r:k-sum(s[0]==r for s in stars) for r in rows}; cneed={c:k-sum(s[1]==c for s in stars) for c in C}
print('rows need',sum(rneed.values()),'cols need',sum(cneed.values()), cneed)
cand=openc+extra; sols=[]
for m in range(1,6):
  for S in itertools.combinations(cand,m):
    if any(touch(a,b) for a,b in itertools.combinations(list(S)+stars,2)): continue
    if any(sum(s[1]==c for s in S)!=cneed[c] for c in C): continue
    if any(sum(s[0]==r for s in S)!=rneed[r] for r in rows): continue
    if any(sum(s[0]==r for s in list(S)+stars)>k for r in range(n)): continue
    sols.append(S)
used={x for S in sols for x in S}; assert not used & set(extra)
for x in extra:
    for r in rows: assert not all(touch(x,y) for y in openc if y[0]==r), nm(x)
print(len(sols),[[nm(x) for x in S] for S in sols]); print('X',[nm(x) for x in extra])
g=["A"*n]*n; col={"A":"#f1f1f1"}
def tint(p,cells,cs):
    im=Image.open(p); d=ImageDraw.Draw(im)
    for r,c in cells: d.rectangle([34+c*cs+3,78+r*cs+3,34+c*cs+cs-3,78+r*cs+cs-3],fill="#ffe680")
    im.save(p)
draw(g,"m_a.png",cats=stars,xs=base,frames=openc,title="Before",colors=col,cs=40); tint("m_a.png",extra,40)
draw(g,"m_b.png",cats=stars,xs=base,new_xs=extra,frames=openc,title="After",colors=col,cs=40)
sp=[]
for i,S in enumerate(sols):
    p=f"m_s{i}.png"; draw(g,p,cats=stars,new_cats=list(S),xs=base+extra,light_xs=[x for x in openc if x not in S],title=f"Solution {i+1}",colors=col,cs=40); sp.append(p)
ims=[Image.open(p) for p in ["m_a.png","m_b.png"]+sp]; w,h=ims[0].size
o=Image.new("RGB",(2*w+20,2*h+20),"white")
for i,im in enumerate(ims): o.paste(im,((i%2)*(w+20),(i//2)*(h+20)))
o.save("mixed.png")
