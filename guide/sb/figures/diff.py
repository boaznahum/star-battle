import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw
n=10; R=lambda r,c:(r-1,c-1); nm=lambda x:f"r{x[0]+1}c{x[1]+1}"
touch=lambda a,b:a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
C=[1,4,7]                         # columns 2,5,8 (0-based)
rows=[0,2]                        # rows 1,3
stars=[R(1,10),R(9,2),R(7,5),R(10,8)]
for a,b in itertools.combinations(stars,2): assert not touch(a,b)
openc=[(r,c) for r in rows for c in C]
given=[(r,c) for r in rows for c in range(n) if (r,c) not in openc+stars]
light=sorted({(r,c) for s in stars for r in range(n) for c in range(n) if touch(s,(r,c))}-set(given)-set(openc))
for x in openc: assert x not in light
base=sorted(set(given+light))
extra=[(r,c) for r in range(n) for c in C if (r,c) not in openc+stars+base]
# needs
rneed={0:1,2:2}; cneed={1:1,4:1,7:1}
print('rows need',sum(rneed.values()),'cols need',sum(cneed.values()))
cand=openc+extra; sols=[]
for k in range(1,7):
  for S in itertools.combinations(cand,k):
    if any(touch(a,b) for a,b in itertools.combinations(list(S)+stars,2)): continue
    if any(sum(s[1]==c for s in S)!=cneed[c] for c in C): continue
    if any(sum(s[0]==r for s in S)!=rneed[r] for r in rows): continue
    if any(sum(s[0]==r for s in S)+sum(s[0]==r for s in stars)>2 for r in range(n)): continue
    sols.append(S)
print(len(sols),'solutions:',[[nm(x) for x in S] for S in sols])
used={x for S in sols for x in S}; assert not used & set(extra)
# not plain exclusion: no X cell touches all open cells of row 1 or row 3
for x in extra:
    for r in rows: assert not all(touch(x,y) for y in openc if y[0]==r)
print('X:',[nm(x) for x in extra])
g=["A"*n]*n; col={"A":"#f1f1f1"}
draw(g,"a.png",cats=stars,xs=base,frames=openc,title="Before: needs 3 and 3",colors=col,cs=40)
im=Image.open("a.png"); d=ImageDraw.Draw(im)
for r,c in extra: d.rectangle([34+c*40+3,78+r*40+3,34+c*40+37,78+r*40+37],fill="#ffe680")
im.save("a.png")
draw(g,"b.png",cats=stars,xs=base,new_xs=extra,frames=openc,title="After: columns 2, 5, 8 full",colors=col,cs=40)
A,B=Image.open("a.png"),Image.open("b.png")
o=Image.new("RGB",(A.width+B.width+20,A.height),"white"); o.paste(A,(0,0)); o.paste(B,(A.width+20,0)); o.save("diffcols.png")
