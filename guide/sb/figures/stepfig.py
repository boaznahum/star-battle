import sys; sys.path.insert(0,'.')
from PIL import Image, ImageDraw
from render_k import _font
CS=56; M=44
RED='#e02020'
def xmark(d,r,c,col=RED,w=6):
    x,y=M+c*CS,M+r*CS; e=CS*0.28
    d.line([(x+CS/2-e,y+CS/2-e),(x+CS/2+e,y+CS/2+e)],fill=col,width=w); d.line([(x+CS/2-e,y+CS/2+e),(x+CS/2+e,y+CS/2-e)],fill=col,width=w)
def panel(title, boxes=(), xs=(), dots=(), rows=4, cols=4, cells=None):
    W=cols*CS+2*M; H=rows*CS+M+76
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); f=_font(16)
    for c in range(cols): d.text((M+c*CS+CS/2,M-14),f"c{c+1}",fill='#555',font=f,anchor='mm')
    for r in range(rows): d.text((M-20,M+r*CS+CS/2),f"r{r+1}",fill='#555',font=f,anchor='mm')
    for r in range(rows):
        for c in range(cols):
            x,y=M+c*CS,M+r*CS
            d.rectangle([x,y,x+CS,y+CS],fill='#b9a4cc' if (r,c) in cells else '#ffffff',outline='#c8c8c8',width=2)
    for (r,c) in dots:
        x,y=M+c*CS+CS/2,M+r*CS+CS/2; d.ellipse([x-9,y-9,x+9,y+9],fill='#222')
    for (rr,cc,col,o) in boxes:
        x,y=M+cc*CS,M+rr*CS
        d.rounded_rectangle([x+o,y+o,x+2*CS-o,y+2*CS-o],radius=8,outline=col,width=6)
    for (r,c) in xs: xmark(d,r,c)
    for j,line in enumerate(title.split('\n')):
        d.text((W/2,M+rows*CS+22+j*24),line,fill='#222',font=_font(18),anchor='mm')
    return im
cells={(0,1),(0,2),(1,0),(1,1),(1,2),(2,1)}
B=(1,0,'#2f7de1',4); R=(0,1,'#e0503a',9)
ps=[panel('1. Find a tip: r2c1\n(only one purple neighbour)',dots=[(1,0)],cells=cells),
    panel('2. Box at the tip, pushed\ntoward it: r2c1, r2c2, r3c2',boxes=[B],cells=cells),
    panel('3. Next uncovered tip r1c2:\nbox r1c2, r1c3, r2c2, r2c3',boxes=[B,R],cells=cells),
    panel('4. 2 boxes, needs 2 stars.\nr2c2 is in both boxes: X',boxes=[B,R],xs=[(1,1)],cells=cells),
    panel('5. Blue is now r2c1 + r3c2.\nr3c1 touches both: X',boxes=[B,R],xs=[(1,1),(2,0)],cells=cells)]
W=sum(p.width for p in ps[:3])+40; H=ps[0].height*2+20
im=Image.new('RGB',(W,H),'white')
for i,p in enumerate(ps): im.paste(p,((i%3)*(p.width+20),(i//3)*(p.height+20)))
im.save('ex/tiling_steps.png'); print(im.size)
