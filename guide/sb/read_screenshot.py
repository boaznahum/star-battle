import _sb
from PIL import Image
import sys, os
# Usage: python3 read_screenshot.py <screenshot>   (set N and the grid's pixel box below for each new screenshot first)
IMG = sys.argv[1] if len(sys.argv) > 1 else sys.exit('usage: python3 read_screenshot.py <screenshot>  (the image is not in the repo; last used on 49728f2c-image.jpg)')
if not os.path.exists(IMG): sys.exit(f'no such image: {IMG}')
im=Image.open(IMG).convert('RGB'); W,H=im.size; print(W,H)
N=14; x0,x1,y0,y1=5,1286,210,1496
cw=(x1-x0)/N; ch=(y1-y0)/N
def dark(p): return sum(p)<200
def thick_v(r,c):  # border between (r,c) and (r,c+1): count dark px horizontally across line at mid
    x=x0+(c+1)*cw; y=int(y0+(r+.5)*ch); n=0
    for dy in (-15,0,15):
        n=max(n,sum(dark(im.getpixel((int(x)+d,y+dy))) for d in range(-8,9)))
    return n
def thick_h(r,c):
    y=y0+(r+1)*ch; x=int(x0+(c+.5)*cw); n=0
    for dx in (-15,0,15):
        n=max(n,sum(dark(im.getpixel((x+dx,int(y)+d))) for d in range(-8,9)))
    return n
vs=[thick_v(r,c) for r in range(N) for c in range(N-1)]; hs=[thick_h(r,c) for r in range(N-1) for c in range(N)]
from collections import Counter
print(sorted(Counter(vs+hs).items()))
V={(r,c):thick_v(r,c)>=8 for r in range(N) for c in range(N-1)}
Hh={(r,c):thick_h(r,c)>=8 for r in range(N-1) for c in range(N)}
lab=[[None]*N for _ in range(N)]; L=0
letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for r in range(N):
  for c in range(N):
    if lab[r][c] is None:
      st=[(r,c)]; lab[r][c]=letters[L]
      while st:
        a,b=st.pop()
        for na,nb,blocked in ((a,b+1,V.get((a,b))),(a,b-1,V.get((a,b-1))),(a+1,b,Hh.get((a,b))),(a-1,b,Hh.get((a-1,b)))):
          if 0<=na<N and 0<=nb<N and lab[na][nb] is None and not blocked:
            lab[na][nb]=letters[L]; st.append((na,nb))
      L+=1
print('regions',L)
for row in lab: print("".join(row))
marks={}
for r in range(N):
  for c in range(N):
    cx=int(x0+(c+.5)*cw); cy=int(y0+(r+.5)*ch)
    n=sum(dark(im.getpixel((cx+dx,cy+dy))) for dx in range(-30,31,2) for dy in range(-30,31,2))
    marks[(r,c)]='*' if n>150 else ('.' if n>3 else ' ')
for r in range(N): print("".join(marks[(r,c)] for c in range(N)))
import json; json.dump(dict(grid=["".join(x) for x in lab],marks=["".join(marks[(r,c)] for c in range(N)) for r in range(N)]),open(_sb.data_out('b2.json'),'w'))
# colors
for Lt in letters[:L]:
    cells=[(r,c) for r in range(N) for c in range(N) if lab[r][c]==Lt]
    r,c=cells[0]; print(Lt,len(cells),'#%02x%02x%02x'%im.getpixel((int(x0+c*cw+12),int(y0+r*ch+12))))
