import sys; sys.path.insert(0,'/home/claude/sb')
from PIL import Image, ImageDraw
from engine_k import tilings, run_bound
from render_k import draw_fragment, draw, _font
from p1draw import G, C
def minbox(cells):
    sh=[(r+2,c+2) for r,c in cells]
    for S in range(1,len(cells)+1):
        T=[t for t in tilings(sh,40,S,limit=200) if len(t)<=S]
        if T: return S,[[(r-2,c-2) for r,c in p] for p in T[0]]
def checks(cells,s):
    R={r for r,c in cells}; Cc={c for r,c in cells}
    return dict(span=max(len(R),len(Cc))>2*s, line=max([run_bound([c for r,c in cells if r==x]) for x in R]+[run_bound([r for r,c in cells if c==x]) for x in Cc])>s, cells=len(cells)>4*s)
# diagram: r1-3c1; r3-5c2 (0-based)
D=[(0,0),(1,0),(2,0),(2,1),(3,1),(4,1)]
m,T=minbox(D); print('diagram min boxes',m,checks(D,2)); assert m==3
green0=[(r,c) for r in range(10) for c in range(10) if G[r][c]=='G']
print('P1 green start rows',sorted({r+1 for r,c in green0}),'min boxes',minbox(green0)[0],checks(green0,2))
late=[(1,9),(2,9),(3,9),(3,8)]; print('P1 green later min boxes',minbox(late)[0]); assert minbox(late)[0]==2
RED='#e0201c'
# panel a
rows=[''.join('B' if (r,c) in D else '.' for c in range(3)) for r in range(6)]
draw_fragment(rows,'/tmp/qa.png',r0=1,c0=1,cs=70,colors={'B':'#8fc7f0'},pad=0.25)
a=Image.open('/tmp/qa.png').convert('RGB'); W,H=a.size
A=Image.new('RGB',(W+90,H+60),'white'); A.paste(a,(0,60)); d=ImageDraw.Draw(A)
X0=30+int(0.25*140)//2; X0=a.size[0]-(3*70)-int(0.25*140)//2
X0=48; Y0=48+60
cols=['#e0503a','#2f7de1','#2aa05a']
for i,(r0,c0) in enumerate([(0,0),(2,0),(4,1)]):
    o=5; x,y=X0+c0*70,Y0+r0*70
    d.rounded_rectangle([x+o,y+o,x+140-o,y+140-o],radius=8,outline=cols[i],width=5)
bx=X0+3*70+20; d.line([bx,Y0,bx,Y0+5*70],fill=RED,width=4)
for yy in (Y0,Y0+5*70): d.line([bx-10,yy,bx,yy],fill=RED,width=4)
d.text((bx+8,Y0+5*35),'5 rows',fill=RED,font=_font(18),anchor='lm')
d.text((10,8),'Diagram (2★): needs 2,',fill='#222',font=_font(19)); d.text((10,32),'but takes 3 boxes',fill='#222',font=_font(19))
A.save('/tmp/qa2.png')
# panel b
draw(G,'/tmp/qb.png',colors=C,frames=green0,cs=40,title='Puzzle 1, start: green')
b=Image.open('/tmp/qb.png').convert('RGB'); B=Image.new('RGB',(b.width+90,b.height),'white'); B.paste(b,(0,0)); d=ImageDraw.Draw(B)
top=34+44; bx=34+10*40+20
d.line([bx,top,bx,top+5*40],fill=RED,width=4)
for yy in (top,top+5*40): d.line([bx-10,yy,bx,yy],fill=RED,width=4)
d.text((bx+6,top+100),'5 rows',fill=RED,font=_font(16),anchor='lm')
Hh=max(A.height,B.height); O=Image.new('RGB',(A.width+B.width+40,Hh),'white')
O.paste(A,(0,(Hh-A.height)//2)); O.paste(B,(A.width+40,0)); O.save('/home/claude/sb/b3/f4_3b_quick.png'); print(O.size)
