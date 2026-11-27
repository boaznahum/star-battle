import sys,json,time; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
d=json.load(open('b2.json')); G=d['grid']; M=d['marks']
b=Board(G,3); t=time.time()
import pickle
sols=b.count_solutions(2); print('solutions',len(sols),round(time.time()-t,1))
S={(r,c) for r,cs in enumerate(sols[0]) for c in cs}
stars={(r,c) for r in range(14) for c in range(14) if M[r][c]=='*'}
xs={(r,c) for r in range(14) for c in range(14) if M[r][c]=='.'}
print('stars',len(stars),'in sol',stars<=S,'wrong X',sorted((r+1,c+1) for r,c in xs&S))
t=time.time(); ok,log=solve_log(b); print('solve',ok,len(log),round(time.time()-t,1))
from collections import Counter; print(Counter(s['tech'] for _,s in log))
for i,(s0,s) in enumerate(log):
    if 'place' in s: assert s['place'] in S
    else: assert not s['dead']&S
def rc(x): return f"r{x[0]+1}c{x[1]+1}"
for i,(s0,s) in enumerate(log,1):
    t=s['tech']
    if t in('exclusion','pressured','shape'):
        x=s['killer']
        print(i,t,'star',rc(x),s['group'],'need',s0.need(s['group']),'open',[rc(y) for y in sorted(s['key'])],'left',[rc(y) for y in sorted(s['left'])],'needafter',s['need'])
    elif t=='forced':
        print(i,t,s['group'],'need',s['need'],'open',[rc(y) for y in sorted(s['key'])],'tiling',[[rc(y) for y in sorted(p)] for p in s['tiling']],'->',rc(s['place']))
    elif t=='single':
        print(i,t,s['group'],[rc(y) for y in sorted(s['key'])])
    else: print(i,t,s.get('lines'),s.get('regs'),[rc(y) for y in sorted(s['dead'])])
