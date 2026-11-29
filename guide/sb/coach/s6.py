exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 's5.py')).read().split("for gid,s,nd")[0])
st.place((2,3))
for i in range(3):
    s=find_step(st); print(i+1,s['tech'],{k:v for k,v in s.items() if k not in('key','tiling')})
    if 'killer' in s:
        t=st.copy(); t.place(s['killer']); print('  blocks',[rc(y) for y in sorted(st.cand-t.cand-{s['killer']})],'open',[rc(y) for y in sorted(s['key'])])
    if 'place' in s: print('  open',[rc(y) for y in sorted(s['key'])])
    apply(st,s)
