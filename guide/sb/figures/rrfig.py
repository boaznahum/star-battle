import sys; sys.path.insert(0,'.')
exec(open('stepfig.py').read().split("cells={(0,1)")[0])
cells={(1,1),(1,2)}
a=panel('Wrong: 2 loose boxes.\n"At most 2" is true but useless',boxes=[(0,0,'#2f7de1',4),(0,2,'#e0503a',4)],cells=cells,rows=3,cols=4)
b=panel('Right: 1 box covers both.\nAt most 1 star',boxes=[(1,1,'#2f7de1',4)],cells=cells,rows=3,cols=4)
im=Image.new('RGB',(a.width*2+20,a.height),'white'); im.paste(a,(0,0)); im.paste(b,(a.width+20,0)); im.save('ex/tiling_rr.png'); print(im.size)
