import sys; sys.path.insert(0,'.')
from PIL import Image, ImageDraw
from render_k import _star, _font
CS=56; M=44
def panel(cells, boxes, stars, title, rows=4, cols=5, r0=1, c0=9, region='#b9c9d9', colors=('#e0503a','#2f7de1','#2aa05a','#a050c8')):
    W=cols*CS+2*M; H=rows*CS+M+20+60
    im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); f=_font(16)
    for c in range(cols): d.text((M+c*CS+CS/2,M-14),f"c{c0+c}",fill='#555',font=f,anchor='mm')
    for r in range(rows): d.text((M-20,M+r*CS+CS/2),f"r{r0+r}",fill='#555',font=f,anchor='mm')
    for r in range(rows):
        for c in range(cols):
            x,y=M+c*CS,M+r*CS
            d.rectangle([x,y,x+CS,y+CS],fill=region if (r,c) in cells else '#ffffff',outline='#c8c8c8',width=2)
    for (r,c) in stars: _star(d,M+c*CS+CS/2,M+r*CS+CS/2,CS*0.34)
    for i,(rr,cc) in enumerate(boxes):
        col=colors[i%len(colors)]; x,y=M+cc*CS,M+rr*CS; o=4+(i%2)*4
        d.rounded_rectangle([x+o,y+o,x+2*CS-o,y+2*CS-o],radius=8,outline=col,width=6)
    for j,line in enumerate(title.split('\n')):
        d.text((W/2,M+rows*CS+24+j*24),line,fill='#222',font=_font(19),anchor='mm')
    return im
cells={(0,1),(1,1),(2,1),(2,2),(2,3),(3,3)}
a=panel(cells,[(0,0),(2,0),(2,2)],[(2,1)],'A: start at the top tip.\n3 boxes, r3c10 alone: star')
b=panel(cells,[(0,0),(1,1),(2,3)][:0]+[(0,0),(2,1),(2,3)],[],'B: also 3 boxes, also true,\nbut no lone cell: no star')
c=panel(cells,[(0,0),(1,0),(2,1),(2,2)],[],'C: 4 boxes.\nProves nothing: try again')
W=a.width*2+20; im=Image.new('RGB',(W,a.height),'white')
for i,p in enumerate((a,b)): im.paste(p,(i*(a.width+20),0))
im.save('ex/tiling_steelblue.png'); print(im.size)
