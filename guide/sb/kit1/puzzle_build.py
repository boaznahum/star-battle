import sys, json; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from engine import *
from render import draw
HEX={'P':'#efb8d0','D':'#de8cb5','R':'#c97878','O':'#f1b07a','Y':'#debd62','G':'#b7d89b','T':'#6ab4b3','B':'#83b9e2','S':'#acbdd6','N':'#6478b0','V':'#977ed1','W':'#a6734f'}
NAME={'P':'light pink','D':'dark pink','R':'red','O':'orange','Y':'yellow','G':'green','T':'teal','B':'light blue','S':'grey-blue','N':'navy','V':'purple','W':'brown'}
KEY={'whatif','squeeze','nblock1','nblock2','lineblock','leftover','frame','eitheror','eitheror-agree'}
def rc(x): return f"row {x[0]+1}, column {x[1]+1}"
def lst(cells):
    cells=sorted(cells)
    from itertools import groupby
    rows={}
    for r,c in cells: rows.setdefault(r,[]).append(c)
    cols={}
    for r,c in cells: cols.setdefault(c,[]).append(r)
    def rng(v):
        v=sorted(v); out=[]; st=v[0]; pv=v[0]
        for x in v[1:]+[None]:
            if x is not None and x==pv+1: pv=x; continue
            out.append(f"{st+1}" if st==pv else f"{st+1}–{pv+1}"); 
            if x is not None: st=pv=x
        return ", ".join(out)
    if len(cols)<len(rows):
        parts=[(f"column {c+1}, row{'s' if len(v)>1 else ''} {rng(v)}") for c,v in sorted(cols.items())]
    else:
        parts=[(f"row {r+1}, column{'s' if len(v)>1 else ''} {rng(v)}") for r,v in sorted(rows.items())]
    return "; ".join(parts)
def gdesc(g):
    k,v=g
    return f"row {v+1}" if k=='row' else f"column {v+1}" if k=='col' else NAME[v]
def text(b,s0,s,merged):
    t=s['tech']
    if t=='whatif':
        x=s['killer']; parts=[]
        for p,g in s['chain']:
            parts.append(f"{gdesc(g)} is left with only {rc(p)}, so {NAME[b.col(p)]}'s cat would go there")
        e=s['empty'][0] if s['empty'] else None
        end=f"then {gdesc(e)} has no open cell left" if e else "then a group has no open cell left"
        return f"What-if (chapter 13): suppose a cat on {rc(x)} ({NAME[b.col(x)]}). "+("; ".join(parts)+"; " if parts else "")+end+". That case breaks, so "+rc(x)+" gets an X."
    if t=='single':
        g=s['group']; x=s['place']
        if g[0]=='color': return f"{NAME[g[1]].capitalize()} has one cell left: {rc(x)}."
        return f"{gdesc(g).capitalize()} has one open cell left: column {x[1]+1} ({NAME[b.col(x)]})." if g[0]=='row' else f"{gdesc(g).capitalize()} has one open cell left: row {x[0]+1} ({NAME[b.col(x)]})."
    dead=set().union(*[m['dead'] for m in merged])
    if t=='shape-line-one-color' and s.get('group',('x',))[0] in ('row','col'):
        g=s['group']; c=b.col(next(iter(s['key'])))
        return f"{gdesc(g).capitalize()}'s open cells are all {NAME[c]}, so {NAME[c]}'s cat is in {gdesc(g)} and every other {NAME[c]} cell gets an X: {lst(dead)} (a line all one color, chapter 5)."
    if t in ('killall','extended') and s['group'][0] in ('row','col') and len(s['key'])>4:
        g=s['group']; grp=s['key']
        from collections import Counter
        c,k=Counter(b.col(y) for y in grp).most_common(1)[0]
        others=[y for y in grp if b.col(y)!=c]
        if len(others)<=2 and all(b.col(x)==c for x in dead):
            return f"Every open cell of {gdesc(g)} is {NAME[c]} except {lst(others)}. These {NAME[c]} cells also see {'that cell' if len(others)==1 else 'those cells'} (same line or touching), so a cat on any of them would empty {gdesc(g)}: {lst(dead)} {'get' if len(dead)>1 else 'gets'} an X (extended kill-all, chapter 6a)."
    if t in ('shape','killall','extended','shape-color-in-line','shape-line-one-color'):
        g=s['group']; grp=s['key']
        techs=[m['tech'] for m in merged]
        rule='shapes, chapter 5' if any(x.startswith('shape') for x in techs) else 'kill-all, chapter 4'
        return f"{gdesc(g).capitalize()} is down to {len(grp)} open cell{'s' if len(grp)>1 else ''} ({lst(grp)}). {lst(dead)[0].upper()+lst(dead)[1:]} {('see' if len(dead)>1 else 'sees')} {'both' if len(grp)==2 else 'all of them'}, so {('they get' if len(dead)>1 else 'it gets')} an X ({rule})."
    if t=='squeeze':
        a,c=s['groups']; ln=s['line']
        lname=f"row {ln[1]+1}" if ln[0]=='row' else f"column {ln[1]+1}" if ln[0]=='col' else NAME[ln[1]]
        who=lst(dead) if len(dead)>1 else rc(s['killer'])
        cat=f"a cat on any of {who}" if len(dead)>1 else f"a cat on {who}"
        tail="So they all get an X." if len(dead)>1 else "So it gets an X."
        if ln[0]=='color':
            return f"Squeeze (chapter 6b): {cat} would leave {gdesc(a)} and {gdesc(c)} with open cells only in {lname}, but {lname} has just one cat. {tail}"
        return f"Squeeze (chapter 6b): {cat} would leave {gdesc(a)} and {gdesc(c)} both needing {lname}, which holds just one cat. {tail}"
        if False:
            return f"Squeeze (chapter 6b): a cat on {rc(s['killer'])} would leave {gdesc(a)} and {gdesc(c)} with open cells only in {lname}, but {lname} has just one cat. So it gets an X."
        return f"Squeeze (chapter 6b): a cat on {rc(s['killer'])} would leave {gdesc(a)} and {gdesc(c)} both needing {lname}, which holds just one cat. So it gets an X."
    if t in ('nblock1','nblock2'):
        k,L=s['lines']; names=[NAME[c] for c in s['colors']]
        names=[', '.join(names[:-1])+' and '+names[-1]] if len(names)>2 else names
        lines=", ".join(str(i+1) for i in L[:-1])+" and "+str(L[-1]+1) if len(L)>1 else str(L[0]+1); kw='Rows' if k=='row' else 'Columns'
        if t=='nblock1': return f"N-block (chapter 8): {kw.lower()} {lines} hold only {' and '.join(names)}. Those colors get an X everywhere else: {lst(dead)}."
        return f"N-block (chapter 8): {' and '.join(names)} lie fully inside {kw.lower()} {lines}. Other colors get an X there: {lst(dead)}."
    def lines_txt(kind,L):
        L=[i+1 for i in L]; w=('rows' if kind=='row' else 'columns') if len(L)>1 else ('row' if kind=='row' else 'column')
        return f"{w} " + (", ".join(map(str,L[:-1]))+" and "+str(L[-1]) if len(L)>1 else str(L[0]))
    if t=='lineblock':
        k,L=s['lines']; ok,O=s['other']
        return f"Line-block (chapter 9): {lines_txt(k,L)} have open cells only in {lines_txt(ok,O)}. Those {('columns' if ok=='col' else 'rows')} get an X everywhere else: {lst(dead)}."
    if t=='leftover':
        k,L=s['lines']; ok,O=s['other']; ins=[NAME[c] for c in s['inside']]
        K=s['N']-s['k']
        return f"Leftover cat (chapter 10): {lines_txt(k,L)} hold {' and '.join(ins)} fully inside, so they need {K} more cat{'s' if K>1 else ''}, and the other open cells lie only in {lines_txt(ok,O)}. So {('those columns get' if ok=='col' else 'those rows get') if K>1 else ('that column gets' if ok=='col' else 'that row gets')} an X outside: {lst(dead)}."
    return f"{t}: {lst(dead)}"
def whatif(st,maxk=3):
    best=None
    for x in sorted(st.cand):
        t=st.copy(); t.place(x); chain=[]
        while not t.broken() and len(chain)<maxk:
            s=find_step(t, only={'single'})
            if not s: break
            chain.append((s['place'],s['group'])); apply(t,s)
        if t.broken() and (best is None or len(chain)<len(best[1])):
            empty=[g for g,cs in t.groups() if not cs and not any((g[0]=='row' and p[0]==g[1]) or (g[0]=='col' and p[1]==g[1]) or (g[0]=='color' and st.b.col(p)==g[1]) for p in t.placed)]
            best=(x,chain,empty)
    if best is None: return None
    x,chain,empty=best
    return dict(tech='whatif',dead={x},killer=x,chain=chain,empty=empty)
def human_log(b):
    st=State(b); log=[]
    while len(st.placed)<b.n:
        assert not st.broken()
        s=find_step(st)
        if s is None: s=either_or(st)
        if s is None: s=whatif(st)
        assert s is not None
        if s['tech']=='squeeze':
            b2=find_step(st, only={'nblock','lineblock','leftover'})
            if b2 and s['dead']<=b2['dead']: s=b2
        if s['tech'] in ('killall','extended','shape') and s.get('group',('x',))[0] in ('row','col'):
            grp=s['key']; cs={b.col(y) for y in grp}
            if len(cs)==1 and all(b.col(x) in cs for x in s['dead']): s=dict(s,tech='shape-line-one-color')
        log.append((st.copy(),s)); apply(st,s)
    return True,log
def build(name, grid, out):
    b=Board(grid); st,log=human_log(b); assert st is True
    moves=[]
    for s0,s in log:
        if moves and s['tech']=='squeeze' and moves[-1]['s']['tech']=='squeeze' and set(moves[-1]['s']['groups'])==set(s['groups']) and moves[-1]['s']['line']==s['line']:
            moves[-1]['merged'].append(s); continue
        if moves and 'place' not in s and s['tech'] not in KEY and moves[-1]['s']['tech'] not in KEY and moves[-1]['s'].get('group')==s.get('group') and 'place' not in moves[-1]['s']:
            moves[-1]['merged'].append(s); continue
        moves.append(dict(s0=s0,s=s,merged=[s]))
    for i,m in enumerate(moves,1): m['n']=i; m['text']=text(b,m['s0'],m['s'],m['merged'])
    # chunks: split around key moves, max 10 moves
    chunks=[]; cur=[]
    for m in moves:
        cur.append(m)
        if len(cur)>=7: chunks.append(cur); cur=[]
    if cur: chunks.append(cur)
    C={k:HEX[k] for k in set(''.join(grid))}
    draw(grid,f'{out}_start.png',cs=52,colors=C)
    pics=[]; doneX=set(); cats=[]
    for ci,ch in enumerate(chunks):
        nums=[]; frames=[]; newlight=set()
        for m in ch:
            s=m['s']
            if 'place' in s:
                before=set(m['s0'].cand); after=State(b,m['s0'].cand,m['s0'].placed); after.place(s['place'])
                nums.append((s['place'],m['n'],'cat')); newlight|=before-after.cand-{s['place']}
            else:
                for mm in m['merged']:
                    for x in mm['dead']: nums.append((x,m['n'],'x'))
        prevX=sorted(doneX); 
        draw(grid,f'{out}_{ci+1}.png',xs=prevX,cats=cats,light_xs=sorted(newlight),numbered=nums,frames=frames,cs=52,colors=C)
        for n_ in nums:
            if n_[2]=='x': doneX.add(n_[0])
            else: cats.append(n_[0])
        doneX|=newlight
        pics.append(dict(file=f'{out}_{ci+1}.png',first=ch[0]['n'],last=ch[-1]['n'],key=[m['s']['tech'] for m in ch if m['s']['tech'] in KEY],items=[(m['n'],m['text']) for m in ch]))
    return dict(moves=len(moves),steps=len(log),pics=pics)
if __name__=='__main__':
    name,jf,out=sys.argv[1:4]
    g=json.load(open(jf))['grid']
    r=build(name,g,out); json.dump(r,open(out+'.json','w'),indent=1)
    print(r['steps'],'steps',r['moves'],'moves',len(r['pics']),'pictures')
    for p in r['pics']:
        print('PIC',p['first'],'-',p['last'],p['key'])
        for n,t in p['items']: print('  ',n,t)
