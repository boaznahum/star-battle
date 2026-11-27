import sys; sys.path.insert(0,'/home/claude/sb')
from render_k import draw
G=["PPPAAAGGGG","PPPPGGGSGG","PPPPPPSSGG","PPPPPPSGGG","PPBPMTTGGG",
   "QPBPMMTTTT","QRBPRMYYTT","QRBPRYYYTT","RRRRRRRYTY","RRRRRRYYYY"]
RAW={'B':'#7b85a0','M':'#94838d','T':'#9e977d','Q':'#81959e','R':'#9a7c88','P':'#8c7b9f','A':'#889490','G':'#819f93','S':'#828999','Y':'#91868c'}
def lighten(h,f=0.3):
    r,g,b=(int(h[i:i+2],16) for i in (1,3,5)); return '#%02x%02x%02x'%tuple(int(v+(255-v)*f) for v in (r,g,b))
C={k:lighten(v) for k,v in RAW.items()}
if __name__=='__main__':
    draw(G,'/home/claude/sb/out/test.png',colors=C,cats=[(0,3),(0,5)],xs=[(0,4)],new_xs=[(1,4)],light_xs=[(1,3)],numbered=[((5,0),1,'cat'),((2,2),2,'x')],frames=[(0,3)],cs=52)
