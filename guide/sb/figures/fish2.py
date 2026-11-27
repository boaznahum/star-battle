import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw
n=10; R=lambda r,c:(r-1,c-1)
stars=[R(2,8),R(5,9),R(8,3),R(10,4)]
openc=[R(2,3),R(2,4),R(5,3),R(5,4)]
def touch(a,b): return a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
given=[R(r,c) for r in (2,5) for c in range(1,11) if R(r,c) not in openc+stars]
light=sorted({(r,c) for s in stars for r in range(n) for c in range(n) if touch(s,(r,c))}-set(given)-set(openc))
extra=[(r,c) for r in range(n) for c in (2,3) if (r,c) not in openc+stars+given+light]
print('extra open:',[f"r{r+1}c{c+1}" for r,c in extra])
# check: every extra cell as a star breaks the count
for t in extra:
    col=t[1]; other=5-col  # 2<->3
    # column of t is then full: rows 2,5 lose that column -> both need the other column (needs 1)
    pass
g=["A"*n]*n; colr={"A":"#f1f1f1"}
def tint(path,cells,cs=40,title=True):
    im=Image.open(path); d=ImageDraw.Draw(im); X0=34; Y0=34+(44 if title else 0)
    for r,c in cells:
        x,y=X0+c*cs,Y0+r*cs; d.rectangle([x+3,y+3,x+cs-3,y+cs-3],fill="#ffe680")
    im.save(path)
draw(g,"a.png",cats=stars,xs=given,light_xs=light,frames=openc,title="1. Before: yellow = open, unknown",colors=colr,cs=40)
tint("a.png",extra)
t=R(1,3)
draw(g,"c.png",cats=stars,xs=given+light,frames=openc,what_cats=[t],what_xs=[R(2,3),R(5,3),R(3,3),R(4,3),R(6,3),R(1,4),R(2,4)],title="2. Test a star on r1c3",colors=colr,cs=40)
tint("c.png",[x for x in extra if x[1]==3 and x not in (R(1,4),)])
draw(g,"b.png",cats=stars,xs=given+light,new_xs=extra,frames=openc,title="3. After: columns 3-4 full",colors=colr,cs=40)
ims=[Image.open(p) for p in ("a.png","c.png","b.png")]
o=Image.new("RGB",(ims[0].width*2+20,ims[0].height*2+20),"white")
o.paste(ims[0],(0,0)); o.paste(ims[1],(ims[0].width+20,0)); o.paste(ims[2],(ims[0].width//2+10,ims[0].height+20)); o.save("fish2.png")
