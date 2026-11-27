import sys,re,time; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from collections import Counter
t=open('/home/claude/sb/kit1/meowdoku-boards.md').read()
boards=[]
m=re.search(r'GRID = \[(.*?)\]',t,re.S); boards.append(('Puzzle1',re.findall(r'"([A-Z]+)"',m.group(1))))
for name,g in re.findall(r'- (IMG_\d+) \([^)]*\): ([A-Z /]+)',t): boards.append((name,g.strip().split(' / ')))
m=re.search(r'Grid: ([A-Z /]+)\.',t); boards.append(('Puzzle22',m.group(1).strip().split(' / ')))
print(len(boards),'boards')
tot=Counter(); bad=0
for name,g in boards:
    b=Board(g,1); t0=time.time()
    sol=b.solution_cells()
    ok,log=solve_log(b)
    for s0,s in log:
        if 'place' in s: assert s['place'] in sol,(name,s)
        else: assert not (s['dead']&sol),(name,s)
    c=Counter(s['tech'] for _,s in log); tot+=c
    if ok is not True: bad+=1
    print(name,len(g),ok,len(log),f"{time.time()-t0:.1f}s",dict(c))
print('unsolved',bad); print(tot)
