import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw
n=10; R=lambda r,c:(r-1,c-1); nm=lambda x:f"r{x[0]+1}c{x[1]+1}"
stars=[R(1,8),R(3,10),R(10,3),R(8,4)]
openc=[R(1,3),R(1,4),R(3,3),R(3,4)]
def touch(a,b): return a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
given=[R(r,c) for r in (1,3) for c in range(1,11) if R(r,c) not in openc+stars]
light=sorted({(r,c) for s in stars for r in range(n) for c in range(n) if touch(s,(r,c))}-set(given)-set(openc))
excl=[R(2,3),R(2,4),R(4,3),R(4,4)]   # touch both open cells of row 1 or row 3 -> exclusion
for x in excl: assert any(all(touch(x,y) for y in openc if y[0]==r) for r in (0,2))
extra=[(r,c) for r in range(n) for c in (2,3) if (r,c) not in openc+stars+given+light+excl]
print('extra open:',[nm(x) for x in extra])
for x in extra: assert not any(touch(x,y) for y in openc)
cand=openc+extra; sols=[]
for k in range(5):
  for S in itertools.combinations(cand,k):
    if any(touch(a,b) for a,b in itertools.combinations(list(S)+stars,2)): continue
    if [sum(s[1]==c for s in S) for c in (2,3)]!=[1,1]: continue
    if [sum(s[0]==r for s in S) for r in (0,2)]!=[1,1]: continue
    sols.append(S)
print('solutions:',[[nm(x) for x in S] for S in sols])
assert not ({x for S in sols for x in S} & set(extra))
g=["A"*n]*n; colr={"A":"#f1f1f1"}
def tint(path,cells,cs=40):
    im=Image.open(path); d=ImageDraw.Draw(im); X0=34; Y0=78
    for r,c in cells: d.rectangle([X0+c*cs+3,Y0+r*cs+3,X0+c*cs+cs-3,Y0+r*cs+cs-3],fill="#ffe680")
    im.save(path)
base=given+light+excl
draw(g,"a.png",cats=stars,xs=base,frames=openc,title="1. Before (yellow: open)",colors=colr,cs=40); tint("a.png",extra)
t=R(5,3)
wx=[R(1,3),R(3,3),R(6,3),R(4,2),R(5,2),R(6,2),R(5,4),R(6,4)]
wx=[x for x in wx if x not in base]
draw(g,"c.png",cats=stars,xs=base,frames=openc,what_cats=[t],what_xs=wx,title="2. Test a star on r5c3",colors=colr,cs=40)
tint("c.png",[x for x in extra if x!=t and x not in wx])
draw(g,"b.png",cats=stars,xs=base,new_xs=extra,frames=openc,title="3. After: columns 3-4 full",colors=colr,cs=40)
ims=[Image.open(p) for p in ("a.png","c.png","b.png")]; w,h=ims[0].size
o=Image.new("RGB",(w*2+20,h*2+20),"white")
o.paste(ims[0],(0,0)); o.paste(ims[1],(w+20,0)); o.paste(ims[2],(w//2+10,h+20)); o.save("fish3.png")
