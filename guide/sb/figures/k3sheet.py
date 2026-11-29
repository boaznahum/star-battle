import sys,pickle; import _sb
from shapes_k import analyse, draw_sheet, normalise
res=pickle.load(open(_sb.DATA + '/k3shapes.pkl','rb'))
items=[]
# order: 5-cell, then 6-cell by ways
for n in (5,6):
    sub=sorted([x for x in res if x[0]==n], key=lambda x:(x[2]['ways'], -len(x[2]['inside_star'])))
    for i,(nn,p,a) in enumerate(sub,1):
        items.append((f"{n}-{i} ({a['ways']} way{'s' if a['ways']>1 else ''})",list(p)))
extra={'2×5':[(r,c) for r in range(2) for c in range(5)],'3×3':[(r,c) for r in range(3) for c in range(3)],'1×7':[(0,c) for c in range(7)]}
for k,v in extra.items():
    a=analyse(v,3); print(k,a['ways'],a['inside_star'],a['inside_x'],a['outside_x'])
    items.append((f"{k} ({a['ways']} ways)",v))
draw_sheet(items,_sb.OUT + '/shapes3.png',3,cols=5,cs=34,label_font=16)
print(len(items))
for name,p in items[:23]:
    a=analyse(p,3); print(name,'stars',len(a['inside_star']),'inX',len(a['inside_x']),'outX',len(a['outside_x']))
