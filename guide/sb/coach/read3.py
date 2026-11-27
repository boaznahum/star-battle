import sys,json; sys.path.insert(0,'/home/claude/sb')
from PIL import Image
im=Image.open('/mnt/user-data/uploads/17149993-image.jpg').convert('RGB'); print(im.size)
N=10; x0,x1,y0,y1=40,1244,150,1430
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
json.dump(marks,open('m3.json','w'))
