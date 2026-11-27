import sys; sys.path.insert(0,'/home/claude/sb')
from PIL import Image, ImageDraw
from render_k import _font
R0,C0,NR,NC=2,5,5,6          # rows 2-6, columns 5-10
REG={(3,7),(3,8),(3,9),(4,6),(4,7),(4,8),(4,9),(5,7),(5,8)}
PIECES=[('#f2a3a3','#c0392b',(3,6),{(3,7),(4,6),(4,7)}),
        ('#8fc7f0','#1f6fb2',(3,8),{(3,8),(3,9),(4,8),(4,9)}),
        ('#b5e3a1','#2a8a3a',(5,7),{(5,7),(5,8)})]
def panel(title, nbox=3, red_x=(), dark_x=(), frames=(), tips=(), cs=64):
    S=2; c=cs*S; m=34*S; top=m+64*S
    W=m+NC*c+20*S; H=top+NR*c+16*S
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    for j,line in enumerate(title.split('\n')): d.text((m-20*S,(8+24*j)*S),line,fill='#222',font=_font(18*S))
    X0,Y0=m,top
    col={}
    for i,(fill,dark,bx,cells) in enumerate(PIECES[:nbox]):
        for x in cells: col[x]=fill
    for r in range(NR):
        for k in range(NC):
            x,y=X0+k*c,Y0+r*c; cell=(r+R0,k+C0)
            d.rectangle([x,y,x+c,y+c],fill=col.get(cell,'#c9d3d8' if cell in REG else '#ffffff'),outline='#cfcfcf',width=2*S)
    for (r,k) in REG:   # region outline
        x,y=X0+(k-C0)*c,Y0+(r-R0)*c
        for dr,dk,seg in ((-1,0,[x,y,x+c,y]),(1,0,[x,y+c,x+c,y+c]),(0,-1,[x,y,x,y+c]),(0,1,[x+c,y,x+c,y+c])):
            if (r+dr,k+dk) not in REG: d.line(seg,fill='#333',width=5*S)
    f=_font(15*S)
    for i in range(NC): d.text((X0+i*c+c//2,top-8*S),str(i+C0),fill='#444',font=f,anchor='ms')
    for i in range(NR): d.text((X0-10*S,Y0+i*c+c//2),str(i+R0),fill='#444',font=f,anchor='rm')
    for i,(fill,dark,(br,bc),cells) in enumerate(PIECES[:nbox]):   # dashed box
        x,y=X0+(bc-C0)*c,Y0+(br-R0)*c; o=6*S; L=2*c-2*o; seg=14*S
        for (a,b,h) in ((x+o,y+o,1),(x+o,y+2*c-o,1),(x+o,y+o,0),(x+2*c-o,y+o,0)):
            t=0
            while t<L:
                e=min(t+seg,L)
                d.line([a+t,b,a+e,b] if h else [a,b+t,a,b+e],fill=dark,width=4*S); t+=2*seg
    for (r,k) in tips:
        x,y=X0+(k-C0)*c+c/2,Y0+(r-R0)*c+c/2; d.ellipse([x-9*S,y-9*S,x+9*S,y+9*S],fill='#222')
    def xm(r,k,colr,w):
        x,y=X0+(k-C0)*c,Y0+(r-R0)*c; q=c*0.3
        d.line([x+q,y+q,x+c-q,y+c-q],fill=colr,width=w*S); d.line([x+c-q,y+q,x+q,y+c-q],fill=colr,width=w*S)
    for p in dark_x: xm(*p,'#3f3f3f',3)
    for p in red_x: xm(*p,'#e0201c',6)
    for (r,k) in frames:
        x,y=X0+(k-C0)*c,Y0+(r-R0)*c; o=3*S
        d.rectangle([x+o,y+o,x+c-o,y+c-o],outline='#000',width=5*S)
    return im.resize((W//S,H//S),Image.LANCZOS)
ims=[panel('1. Tips r4c6, r3c9\n(fewest open neighbours)',nbox=0,tips=[(4,6),(3,9)]),
     panel('2. Red box at tip r4c6:\nr3c7; r4c6-7',nbox=1),
     panel('3. Blue at tip r3c9, green\nfor r5c7-8: 3 boxes = need 3',nbox=3),
     panel('4. X inside: r4c7, r4c8\n(touch all of green)',red_x=[(4,7),(4,8)]),
     panel('5. X outside: r3c6 (red),\nr6c7, r6c8 (green)',dark_x=[(4,7),(4,8)],red_x=[(3,6),(6,7),(6,8)],frames=[(6,8)])]
w,h=ims[0].size; g=24
out=Image.new('RGB',(3*w+2*g,2*h+g),'white')
for i,im in enumerate(ims): out.paste(im,((i%3)*(w+g),(i//3)*(h+g)))
out.save('/home/claude/sb/b3/bluegrey_tiling.png'); print(out.size)
