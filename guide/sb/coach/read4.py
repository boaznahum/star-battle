import sys,json; import _sb
from PIL import Image
import sys, os
# Usage: python3 coach/read4.py <screenshot>   (set N and the grid's pixel box below for each new screenshot first)
IMG = sys.argv[1] if len(sys.argv) > 1 else sys.exit('usage: python3 coach/read4.py <screenshot>  (the image is not in the repo; last used on 49e7e745-image.jpg)')
if not os.path.exists(IMG): sys.exit(f'no such image: {IMG}')
im=Image.open(IMG).convert('RGB'); print(im.size)
N=10; x0,x1,y0,y1=40,1250,115,1395
cw=(x1-x0)/N; ch=(y1-y0)/N
def lum(p): return sum(p)
marks=[]
for r in range(N):
    row=''
    for c in range(N):
        cx=int(x0+(c+.5)*cw); cy=int(y0+(r+.5)*ch)
        n=sum(lum(im.getpixel((cx+dx,cy+dy)))<160 for dx in range(-34,35,2) for dy in range(-34,35,2))
        row+='*' if n>120 else ('.' if n>4 else ' ')
    marks.append(row)
for m in marks: print(m)
json.dump(marks,open(_sb.data_out('m4.json'),'w'))
