import sys,json; sys.path.insert(0,'/home/claude/sb')
from build_short import ShortBuilder
d=json.load(open('b2.json'))
names=dict(A='light teal',B='steel blue',C='lilac',D='cream',E='mint',F='taupe',G='lavender',H='light grey',I='olive',J='peach',K='green',L='rose',M='periwinkle',N='pink')
cols=dict(A='#cee0e2',B='#b9c9d9',C='#dbcbd6',D='#f4ecbd',E='#ecf7e7',F='#d6c9c3',G='#e5e4f4',H='#e3dfde',I='#cfcb9b',J='#f1d4b6',K='#c4dbbe',L='#eabdc0',M='#bfbedd',N='#fbd8dc')
B=ShortBuilder(d['grid'],3,names,cols); r=B.build('/tmp/p2s',per=7)
for p in r['pics']:
    for i,t,ru,l in p['items']: print(f"**{i}.** {t} *({ru})*")
