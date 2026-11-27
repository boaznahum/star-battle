import sys; import _sb
from PIL import Image, ImageDraw
from render_k import _star, _font
RED, BLUE = "#f2a3a3", "#8fc7f0"
NR, NC = 5, 4
PIECE = {(1,1):RED, (2,1):BLUE, (3,1):BLUE, (3,2):BLUE}   # 0-based: r2c2 red; r3c2,r4c2,r4c3 blue
BOXES = [((0,1),RED), ((2,1),BLUE)]                         # top-left of each 2x2 box
SHAPE = set(PIECE)
def draw(path, title, red_x=(), dark_x=(), grey_x=(), stars=(), boxes=True, cs=64, red_stars=()):
    S=2; c=cs*S; m=34*S; top=m+40*S
    W=m+NC*c+20*S; H=top+NR*c+20*S
    im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
    d.text((m,10*S),title,fill="#222",font=_font(18*S))
    X0,Y0=m,top
    for r in range(NR):
        for k in range(NC):
            x,y=X0+k*c,Y0+r*c
            d.rectangle([x,y,x+c,y+c],fill=PIECE.get((r,k),"#ffffff"),outline="#cfcfcf",width=2*S)
    # thick outline of the shape
    for (r,k) in SHAPE:
        x,y=X0+k*c,Y0+r*c
        for dr,dk,seg in ((-1,0,[x,y,x+c,y]),(1,0,[x,y+c,x+c,y+c]),(0,-1,[x,y,x,y+c]),(0,1,[x+c,y,x+c,y+c])):
            if (r+dr,k+dk) not in SHAPE: d.line(seg,fill="#333",width=5*S)
    f=_font(15*S)
    for i in range(NC): d.text((X0+i*c+c//2,top-8*S),str(i+1),fill="#444",font=f,anchor="ms")
    for i in range(NR): d.text((X0-10*S,Y0+i*c+c//2),str(i+1),fill="#444",font=f,anchor="rm")
    if boxes:
        for (r,k),col in BOXES:
            x,y=X0+k*c,Y0+r*c; o=6*S
            dark={"#f2a3a3":"#c0392b","#8fc7f0":"#1f6fb2"}[col]
            # dashed square
            L=2*c-2*o; seg=14*S
            for (a,b,horiz) in ((x+o,y+o,1),(x+o,y+2*c-o,1),(x+o,y+o,0),(x+2*c-o,y+o,0)):
                t=0
                while t<L:
                    e=min(t+seg,L)
                    if horiz: d.line([a+t,b,a+e,b],fill=dark,width=4*S)
                    else: d.line([a,b+t,a,b+e],fill=dark,width=4*S)
                    t+=2*seg
    def xm(r,k,col,w):
        x,y=X0+k*c,Y0+r*c; q=c*0.3
        d.line([x+q,y+q,x+c-q,y+c-q],fill=col,width=w*S); d.line([x+c-q,y+q,x+q,y+c-q],fill=col,width=w*S)
    for p in grey_x: xm(*p,"#a3a3a3",3)
    for p in dark_x: xm(*p,"#3f3f3f",3)
    for p in red_x: xm(*p,"#e0201c",6)
    for r,k in stars: _star(d,X0+k*c+c/2,Y0+r*c+c/2,c*0.36)
    for r,k in red_stars: _star(d,X0+k*c+c/2,Y0+r*c+c/2,c*0.40,fill='#e0201c',outline='#4a0000')
    im=im.resize((W//S,H//S),Image.LANCZOS); im.save(path); return im
s3_grey=[(0,0),(0,1),(0,2),(1,0),(1,2),(2,0),(2,2)]
ims=[draw(_sb.OUT+'/l1.png','Step 1: tile'),
     draw(_sb.OUT+'/l2.png','Step 2: X inside',red_x=[(2,1)]),
     draw(_sb.OUT+'/l3.png','Step 3: lone cell = star',dark_x=[(2,1)],red_x=s3_grey,red_stars=[(1,1)]),
     draw(_sb.OUT+'/l4.png','Step 4: X outside',dark_x=[(2,1)]+s3_grey,stars=[(1,1)],red_x=[(4,1),(4,2)])]
for i,im in enumerate(ims,1): im.save(f'{_sb.OUT}/fL_step{i}.png')
W=sum(i.width for i in ims)+3*24; H=max(i.height for i in ims)
out=Image.new("RGB",(W,H),"white"); x=0
for i in ims: out.paste(i,(x,0)); x+=i.width+24
out.save(_sb.OUT + '/fL_steps.png'); print(out.size)
