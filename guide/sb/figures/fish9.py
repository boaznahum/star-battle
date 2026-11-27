import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw
n=10; R=lambda r,c:(r-1,c-1)
touch=lambda a,b:a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
openc=[R(1,3),R(1,4),R(3,3),R(3,4)]
rowstars=[R(1,8),R(3,10)]; colstars=[R(10,3),R(8,4)]
excl=[R(2,3),R(2,4),R(4,3),R(4,4)]
def panel(path,stars,title,red):
    given=[R(r,c) for r in (1,3) for c in range(1,11) if R(r,c) not in openc+stars]
    light=sorted({(r,c) for s in stars for r in range(n) for c in range(n) if touch(s,(r,c))}-set(given)-set(openc))
    base=sorted(set(given+light+excl))
    extra=[(r,c) for r in range(n) for c in (2,3) if (r,c) not in openc+stars+base]
    for x in extra: assert not any(touch(x,y) for y in openc)
    draw(["A"*n]*n,path,cats=stars,xs=base,new_xs=extra if red else (),frames=openc,title=title,colors={"A":"#f1f1f1"},cs=40)
    if not red:
        im=Image.open(path); d=ImageDraw.Draw(im)
        for r,c in extra: d.rectangle([34+c*40+3,78+r*40+3,34+c*40+37,78+r*40+37],fill="#ffe680")
        im.save(path)
    return extra
eA=panel("A.png",rowstars,"A. Rows need 2, columns need 4",False)
eB=panel("B.png",rowstars+colstars,"B. Rows need 2, columns need 2",True)
print([f"r{r+1}c{c+1}" for r,c in eB])
A,B=Image.open("A.png"),Image.open("B.png")
o=Image.new("RGB",(A.width+B.width+20,A.height),"white"); o.paste(A,(0,0)); o.paste(B,(A.width+20,0)); o.save("f9_2.png")
