import sys; import _sb; sys.path.insert(0, _sb.SB + '/kit1')
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image, ImageDraw
from render_k import draw, _font, color_map
from engine import Board, State, find_step, apply
RED="#e0201c"
def touch(a,b): return a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
def dashes(d,p0,p1,col,w,seg=10):
    (x0,y0),(x1,y1)=p0,p1; L=max(abs(x1-x0),abs(y1-y0)); t=0
    while t<L:
        e=min(t+seg,L)
        d.line([x0+(x1-x0)*t/L,y0+(y1-y0)*t/L,x0+(x1-x0)*e/L,y0+(y1-y0)*e/L],fill=col,width=w); t+=2*seg
def diagram(path,title,region,K,n=6,cs=52):
    for y in region: assert touch(K,y) or y[0]==K[0] or y[1]==K[1], y
    assert not all(touch(K,y) for y in region)
    m=30; top=m+34; W=m+n*cs+12; H=top+n*cs+12
    im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
    d.text((m,8),title,fill="#222",font=_font(17))
    X0,Y0=m,top
    for r in range(n):
        for k in range(n):
            x,y=X0+k*cs,Y0+r*cs
            d.rectangle([x,y,x+cs,y+cs],fill="#b5e3a1" if (r,k) in region else "white",outline="#cfcfcf",width=1)
    for (r,k) in region:
        x,y=X0+k*cs,Y0+r*cs
        for dr,dk,s in ((-1,0,[x,y,x+cs,y]),(1,0,[x,y+cs,x+cs,y+cs]),(0,-1,[x,y,x,y+cs]),(0,1,[x+cs,y,x+cs,y+cs])):
            if (r+dr,k+dk) not in region: d.line(s,fill="#333",width=3)
    f=_font(13)
    for i in range(n):
        d.text((X0+i*cs+cs//2,top-6),str(i+1),fill="#444",font=f,anchor="ms")
        d.text((X0-8,Y0+i*cs+cs//2),str(i+1),fill="#444",font=f,anchor="rm")
    r,k=K; cy=Y0+r*cs+cs//2; cx=X0+k*cs+cs//2
    dashes(d,(X0+4,cy),(X0+n*cs-4,cy),"#e07a78",3); dashes(d,(cx,Y0+4),(cx,Y0+n*cs-4),"#e07a78",3)
    x,y=X0+k*cs,Y0+r*cs; p=cs*0.25
    d.rectangle([x+2,y+2,x+cs-2,y+cs-2],fill="white")
    d.line([x+p,y+p,x+cs-p,y+cs-p],fill=RED,width=6); d.line([x+cs-p,y+p,x+p,y+cs-p],fill=RED,width=6)
    im.save(path); return im
A=diagram("dA.png","A hook",[(0,2),(1,2),(1,3),(2,3),(2,4),(2,5)],(2,2))
B=diagram("dB.png","A long S",[(2,0),(2,1),(3,1),(3,2),(4,2),(5,2)],(2,2))
# practice board 7x7 1 star
g=['CAAABBB','CCCABBF','GGCDBDF','GEDDDDF','GEEDFFF','GEFFFFF','GGGFFFF']
assert len(Board(g).count_solutions())==1
print(color_map(g))
draw(g,"pr.png",numbered=[((0,4),1,'x'),((1,2),2,'x'),((2,0),3,'x')],frames=[(0,0),(1,0),(1,1),(2,2)],cs=56)
P=Image.open("pr.png"); d=ImageDraw.Draw(P)
cs=56; X0=34; Y0=34; r,k=2,0; cy=Y0+r*cs+cs//2; cx=X0+k*cs+cs//2
dashes(d,(cx+cs//2,cy),(X0+7*cs-4,cy),"#c0392b",3); dashes(d,(cx,Y0+4),(cx,cy-cs//2),"#c0392b",3)
W=A.width+B.width+20; H=max(A.height,B.height)+20+P.height
out=Image.new("RGB",(max(W,P.width),H),"white")
out.paste(A,(0,0)); out.paste(B,(A.width+20,0)); out.paste(P,((out.width-P.width)//2,A.height+20))
out.save("f5_2_see.png"); print(out.size)
