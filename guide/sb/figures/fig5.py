import sys,itertools; sys.path.insert(0,'/home/claude/sb')
from render_k import draw_fragment, _font
from PIL import Image, ImageDraw
def touch(a,b): return a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
SH=[('1×3',[(0,0),(0,1),(0,2)]),('S / Z',[(0,0),(1,0),(1,1),(2,1)]),('L',[(0,0),(1,0),(2,0),(2,1)]),
    ('T',[(0,0),(0,1),(0,2),(1,1)]),('P',[(0,0),(0,1),(1,0),(1,1),(2,0)]),('2×3',[(r,c) for r in range(2) for c in range(3)]),
    ('U',[(0,0),(1,0),(1,1),(1,2),(0,2)]),('Plus',[(0,1),(1,0),(1,1),(1,2),(2,1)])]
tiles=[]
for name,cells in SH:
    pl=[p for p in itertools.combinations(cells,2) if not touch(*p)]
    al=set(cells); nv=set(cells)
    for p in pl: al&=set(p); nv-=set(p)
    R=max(r for r,c in cells)+1; Cc=max(c for r,c in cells)+1
    rows=["".join('T' if (r,c) in cells else '.' for c in range(Cc)) for r in range(R)]
    f=f'/home/claude/sb/out/sh_{len(tiles)}.png'
    draw_fragment(rows,f,cats=sorted(al),new_xs=sorted(nv),labels=False,cs=48,pad=0.25,colors={'T':'#c8c1a4'})
    tiles.append((name,Image.open(f),len(pl)))
W=260;H=250
im=Image.new('RGB',(W*4,H*2),'white'); d=ImageDraw.Draw(im); fn=_font(20)
for i,(name,t,n) in enumerate(tiles):
    x,y=(i%4)*W,(i//4)*H
    im.paste(t,(x+(W-t.width)//2,y+10+(190-t.height)//2))
    d.text((x+W//2,y+222),name,fill='#222',font=fn,anchor='mm')
im.save('/home/claude/sb/out/f5_1.png'); print(im.size)
