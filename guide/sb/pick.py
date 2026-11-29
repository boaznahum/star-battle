import sys,pickle,glob,json; import _sb
from engine_k import *
from render_k import draw
want=['forced','exclusion','shape','regioninline','lineinregion','pressured','squeeze','nblock1','nblock2','shapeblock','finned','eitheror','whatif']
grids=[]
for f in [_sb.DATA + '/harvest_8_7.pkl', _sb.DATA + '/harvest_10_11.pkl']:
    d=pickle.load(open(f,'rb')); grids+=[g for g,_,_ in d['boards']]
got={}
for g in grids:
    b=Board(g,2); ok,log=solve_log(b)
    for i,(s0,s) in enumerate(log):
        t=s['tech']
        if t in want and t not in got and i>=3:
            if 'dead' in s and t in('exclusion','pressured','shape') and len(s0.placed)<2: continue
            got[t]=(g,i,s0,s)
    if len(got)==len(want): break
print(sorted(got), set(want)-set(got))
pickle.dump(got,open(_sb.data_out('ex/picked.pkl'),'wb'))
