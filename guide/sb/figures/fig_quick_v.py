# Figure 4.3c: the V shape (needs 2) passes all three quick checks but needs 3 boxes.
import sys; sys.path.insert(0,'/home/claude/sb')
from PIL import Image, ImageDraw
from engine_k import tilings, run_bound
from shapes_k import placements
from render_k import draw_fragment, _font
V=[(0,0),(0,1),(0,2),(1,0),(2,0)]   # r1c1-3; r2-3c1
s=2
R={r for r,c in V}; C={c for r,c in V}
assert not max(len(R),len(C))>2*s
assert not max([run_bound([c for r,c in V if r==x]) for x in R]+[run_bound([r for r,c in V if c==x]) for x in C])>s
assert not len(V)>4*s
sh=[(r+2,c+2) for r,c in V]
assert not any(len(t)<=2 for t in tilings(sh,40,2,limit=500)) and any(len(t)<=3 for t in tilings(sh,40,3,limit=50))
tips=[(0,0),(0,2),(2,0)]; assert tips in [list(p) for p in placements(V,3)]
rows=[''.join('B' if (r,c) in V else '.' for c in range(4)) for r in range(4)]
draw_fragment(rows,'/tmp/v.png',r0=1,c0=1,cs=70,colors={'B':'#8fc7f0'},pad=0.25,frames=tips)
a=Image.open('/tmp/v.png').convert('RGB')
A=Image.new('RGB',(max(a.width,380),a.height+64),'white'); A.paste(a,(0,64)); d=ImageDraw.Draw(A)
X0,Y0=48,48+64
for (r0,c0),col in (((0,0),'#e0503a'),((0,2),'#2f7de1'),((2,0),'#2aa05a')):
    o=5; x,y=X0+c0*70,Y0+r0*70
    d.rounded_rectangle([x+o,y+o,x+140-o,y+140-o],radius=8,outline=col,width=5)
d.text((8,6),'Needs 2, passes all 3 checks,',fill='#222',font=_font(18)); d.text((8,32),'3 tips don\'t touch: 3 boxes',fill='#222',font=_font(18))
A.save('/home/claude/sb/b3/f4_3c_v.png'); print(A.size,'checks pass, min boxes 3')
