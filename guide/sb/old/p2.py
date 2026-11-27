import sys,json; sys.path.insert(0,'/home/claude/sb')
from build_k import Builder
d=json.load(open('b2.json'))
names=dict(A='light teal',B='steel blue',C='lilac',D='cream',E='mint',F='taupe',G='lavender',H='light grey',I='olive',J='peach',K='green',L='rose',M='periwinkle',N='pink')
cols=dict(A='#cee0e2',B='#b9c9d9',C='#dbcbd6',D='#f4ecbd',E='#ecf7e7',F='#d6c9c3',G='#e5e4f4',H='#e3dfde',I='#cfcb9b',J='#f1d4b6',K='#c4dbbe',L='#eabdc0',M='#bfbedd',N='#fbd8dc')
B=Builder(d['grid'],3,names,cols); r=B.build('/home/claude/b2/out/p2',per=7)
json.dump(r,open('/home/claude/b2/out/p2.json','w'),indent=1)
print(r['moves'],r['level'],r['hardest'],r['used'])
for p in r['pics']:
    for i,t,ru,l in p['items']: print(i,t,'|',ru)
