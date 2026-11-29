import sys,pickle; import _sb
from engine_k import *
got=pickle.load(open(_sb.DATA + '/ex/picked.pkl','rb'))
c=pickle.load(open(_sb.DATA + '/clean.pkl','rb'))
for t, i in (('leftover', 0), ('revleft', 0), ('frame', 1), ('crosscount', 0)):   # skip a rule clean.py found too few examples for
    if len(c.get(t, [])) > i: got[t] = c[t][i][:4]
pickle.dump(got,open(_sb.data_out('ex/all.pkl'),'wb'))
def rc(x): return f"r{x[0]+1}c{x[1]+1}"
for t,(g,i,s0,s) in got.items():
    print('=====',t,len(g),'step',i,'stars',sorted(rc(x) for x in s0.placed))
    for row in g: print('   ',row)
    print('   ', {k:v for k,v in s.items() if k not in('key','out','tiling','chain','left')})
    if 'key' in s: print('    key',[rc(x) for x in sorted(s['key'])])
    if 'tiling' in s: print('    tiling',[[rc(y) for y in sorted(p)] for p in s['tiling']])
    if 'left' in s: print('    left',[rc(y) for y in sorted(s['left'])] if not isinstance(s['left'],int) else s['left'])
    if 'killer' in s:
        t2=s0.copy(); t2.place(s['killer']); print('    blocks',[rc(y) for y in sorted(s0.cand-t2.cand-{s['killer']})])
    if 'groups' in s:
        t2=s0.copy(); t2.place(s['killer'])
        for gg in s['groups']: print('    group',gg,'need',t2.need(gg),[rc(y) for y in sorted(t2.open(gg))])
        print('    lines',s['lines'],[t2.need(l) for l in s['lines']])
    if t=='eitheror':
        print('    group',s['group'],[rc(y) for y in sorted(s['key'])])
    if t=='whatif': print('    chain',[(x['tech'],rc(x['place'])) for x in s['chain']])
