import sys, itertools; import _sb
import os; os.chdir(_sb.OUT)   # pictures (also the temporary panels) go to out/
from PIL import Image
from render_k import draw
n=10; R=lambda r,c:(r-1,c-1)
stars=[R(2,8),R(5,9),R(8,3),R(10,4)]
openc=[R(2,3),R(2,4),R(5,3),R(5,4)]
def touch(a,b): return a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
given=[R(r,c) for r in (2,5) for c in range(1,11) if R(r,c) not in openc+stars]
light=sorted({(r,c) for s in stars for r in range(n) for c in range(n) if touch(s,(r,c))}-set(given)-set(openc))
# brute force: columns 3,4 need 1 more each; rows 2,5 need 1 more each from c3-4
cand=[(r,c) for r in range(n) for c in (2,3) if (r,c) not in stars and (r,c) not in given and (r,c) not in light]
sols=[]
for k in range(0,5):
    for S in itertools.combinations(cand,k):
        if any(touch(a,b) for a,b in itertools.combinations(list(S)+stars,2)): continue
        if sum(1 for s in S if s[1]==2)!=1 or sum(1 for s in S if s[1]==3)!=1: continue
        if sum(1 for s in S if s[0]==1)!=1 or sum(1 for s in S if s[0]==4)!=1: continue
        sols.append(S)
print('solutions:',[[f"r{r+1}c{c+1}" for r,c in S] for S in sols])
used={x for S in sols for x in S}
red=sorted(set(cand)-used); print('X:',[f"r{r+1}c{c+1}" for r,c in red])
g=["A"*n]*n; col={"A":"#f1f1f1"}
draw(g,"a.png",cats=stars,xs=given,light_xs=light,frames=openc,title="Before",colors=col,cs=40)
draw(g,"b.png",cats=stars,xs=given+light,new_xs=red,frames=openc,title="After: columns 3-4 full",colors=col,cs=40)
A,B=Image.open("a.png"),Image.open("b.png")
o=Image.new("RGB",(A.width+B.width+20,A.height),"white"); o.paste(A,(0,0)); o.paste(B,(A.width+20,0)); o.save("fish.png")
