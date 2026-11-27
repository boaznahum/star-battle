exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 's3.py')).read().split("s=find_step(st)")[0].replace("print(","(lambda *a,**k:None)("))
st.cand.discard((7,7))
for i in range(4):
    s=find_step(st)
    info={k:v for k,v in s.items() if k not in('key','tiling')}
    print(i+1,s['tech'],info)
    if 'killer' in s:
        t=st.copy(); t.place(s['killer']); print('  blocks',[rc(y) for y in sorted(st.cand-t.cand-{s['killer']})],'left',[rc(y) for y in sorted(s.get('left',[]))],'groupopen',[rc(y) for y in sorted(s['key'])])
    if 'tiling' in s: print('  tiling',[[rc(y) for y in p] for p in s['tiling']],'open',[rc(y) for y in sorted(s['key'])])
    apply(st,s)
