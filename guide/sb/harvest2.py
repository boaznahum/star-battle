import sys,time,pickle,glob; import _sb
from engine_k import *
SIMPLE={'single','forced','inline','exclusion','forcedpressure','squeeze','counting','shapeblock'}
# note: 'counting' in find_step runs nblock first and lineblock/leftover later; restrict counting to nblock
def simple_step(st):
    for f in (rule_single, rule_forced):
        s=f(st)
        if s: return s
    s=rule_counting(st,maxN=1,which=('nblock',))
    if s: s['tech']='lineinregion' if s['tech']=='nblock1' else 'regioninline'; return s
    for f in (rule_exclusion, rule_forced_pressure, rule_squeeze):
        s=f(st)
        if s: return s
    s=rule_counting(st,which=('nblock',))
    if s: return s
    return rule_shapeblock(st)
RULES={'lineblock':lambda st: rule_counting(st,which=('lineblock',)),
 'leftover':lambda st: rule_counting(st,which=('leftover',)),
 'revleft':rule_revleft,'frame':rule_frame,'crosscount':rule_crosscount,
 'finned':lambda st: rule_squeeze(st,finned=True)}
grids=[]
for f in glob.glob(_sb.DATA + '/harvest_*.pkl'):
    d=pickle.load(open(f,'rb')); grids+=[g for g,_,_ in d['boards']]
found={r:[] for r in RULES}
t0=time.time()
for gi,g in enumerate(grids):
    b=Board(g,2); sol=b.solution_cells()
    for R,fn in RULES.items():
        if len(found[R])>=6: continue
        st=State(b); steps=0
        while len(st.placed)<b.n*2 and steps<200:
            steps+=1
            s=simple_step(st)
            if s is None:
                s=fn(st)
                if s:
                    assert not s['dead']&sol
                    found[R].append((g,st.copy(),s)); 
            if s is None: s=find_step(st)
            if s is None: s=either_or(st)
            if s is None: s=whatif(st)
            if s is None: break
            apply(st,s)
    if time.time()-t0>500: break
print({r:len(v) for r,v in found.items()}, f'{time.time()-t0:.0f}s')
pickle.dump(found,open(_sb.data_out('found2.pkl'),'wb'))
