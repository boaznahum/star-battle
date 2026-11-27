import sys,pickle; import _sb
from engine_k import *
from render_k import draw
got=pickle.load(open(_sb.DATA + '/ex/picked.pkl','rb')); c=pickle.load(open(_sb.DATA + '/clean.pkl','rb'))
def rc(x): return f"r{x[0]+1}c{x[1]+1}"
def pic(name,g,s0,new=(),frames=(),test=None,star=None):
    xs=[x for x in Board(g,2).cells if x not in s0.cand and x not in s0.placed]
    kw={}
    if test:
        t=s0.copy(); t.place(test); kw=dict(what_cats=[test],what_xs=sorted(s0.cand-t.cand-{test}))
    cats=sorted(s0.placed)+([star] if star else [])
    lx=[]
    if star:
        t=s0.copy(); t.place(star); lx=sorted(s0.cand-t.cand-{star})
    draw(g,f'{_sb.OUT}/{name}.png',cats=cats,xs=xs,new_xs=sorted(new),frames=sorted(frames),light_xs=lx,cs=48,**kw)
    b=Board(g,2); sol=b.solution_cells()
    assert not set(new)&sol and (star is None or star in sol)
E={}
g,i,s0,s=got['forced']; pic('f2_5',g,s0,frames=s['key'],star=s['place'])
g,i,s0,s=got['exclusion']; pic('f4_3',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['shape']; pic('f4_4',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['regioninline']; pic('f5_4',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['lineinregion']; pic('f5_5',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['pressured']; pic('f6a_2',g,s0,test=s['killer'],frames=s['key'])
g,i,s0,s=got['squeeze']; t=s0.copy(); t.place(s['killer']); pic('f6b_1',g,s0,test=s['killer'],frames=set().union(*[t.open(x) for x in s['groups']]))
g,i,s0,s=got['nblock2']; pic('f8_2',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['nblock1']; pic('f8_3',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['shapeblock']; pic('f8a_1',g,s0,new=s['dead'],frames=s['key'])
g,i,s0,s=got['finned']; t=s0.copy(); t.place(s['killer']); pic('f8b_1',g,s0,test=s['killer'],frames=set().union(*[t.open(x) for x in s['groups']]))
g,i,s0,s,ex=c['leftover'][0]; pic('f10_1',g,s0,new=ex,frames=s['key'])
g,i,s0,s,ex=c['revleft'][0]; pic('f10a_1',g,s0,new=ex,frames=s['key'])
print('revleft grid'); [print('  ',r) for r in g]; print(' out',sorted(rc(x) for x in s['out']),'dead',sorted(rc(x) for x in s['dead']))
g,i,s0,s,ex=c['frame'][1]; pic('f11_1',g,s0,new=ex,frames=s['key'])
print('frame grid'); [print('  ',r) for r in g]; print(' stars',sorted(rc(x) for x in s0.placed),'rows',s['rows'],'cols',s['cols'],'inside',s['inside'],'dead',sorted(rc(x) for x in s['dead']),'extra',sorted(rc(x) for x in ex))
print(' needs row6',s0.need(('row',5)),'col5',s0.need(('col',4)),'F',s0.need(('reg','F')),'J',s0.need(('reg','J')))
print(' F open',sorted(rc(x) for x in s0.open(('reg','F'))),'J open',sorted(rc(x) for x in s0.open(('reg','J'))))
g,i,s0,s,ex=c['crosscount'][0]; pic('f11a_1',g,s0,new=ex,frames=s['key'])
print('cross grid'); [print('  ',r) for r in g]; print(' stars',sorted(rc(x) for x in s0.placed),'needs r1',s0.need(('row',0)),'r3',s0.need(('row',2)),'c4',s0.need(('col',3)))
for R in s['inside']: print('  ',R,'need',s0.need(('reg',R)),sorted(rc(x) for x in s0.open(('reg',R))))
print(' dead',sorted(rc(x) for x in s['dead']),'extra',sorted(rc(x) for x in ex))
g,i,s0,s,ex=c['leftover'][0]
print('leftover needs c5',s0.need(('col',4)),'c7',s0.need(('col',6)),'G',s0.need(('reg','G')),sorted(rc(x) for x in s0.open(('reg','G'))),'row8',s0.need(('row',7)),sorted(rc(x) for x in s0.open(('row',7))),'dead',sorted(rc(x) for x in s['dead']))
# either-or / what-if chains
g,i,s0,s=got['eitheror']; b=Board(g,2)
for x in sorted(s['key']):
    t=s0.copy(); t.place(x); seq=[]
    for _ in range(3):
        if t.broken(): break
        st=find_step(t)
        if not st: break
        seq.append((st['tech'],rc(st['place']) if 'place' in st else sorted(rc(y) for y in st['dead']), st.get('group'))); apply(t,st)
    bad=[gg for gg,ss,nn in t.groups() if capacity(t,ss,nn)<nn]
    print('eitheror',rc(x),seq,'broken',t.broken(),bad)
pic('f13_1',g,s0,test=s['broken'],frames=s['key'])
g,i,s0,s=got['whatif']; t=s0.copy(); t.place(s['killer'])
for st in s['chain']: apply(t,st)
print('whatif chain',[(x['tech'],rc(x['place']),x['group']) for x in s['chain']],'broken groups',[(gg,nn,sorted(rc(y) for y in ss)) for gg,ss,nn in t.groups() if capacity(t,ss,nn)<nn])
pic('f13_2',g,s0,test=s['killer'])
