"""Short cell notation: r2c10, r2-4c10, r4c9-10, r3-4c9-10, r2,4c10."""
def _runs(v):
    v=sorted(set(v)); out=[]; st=pv=v[0]
    for x in v[1:]+[None]:
        if x is not None and x==pv+1: pv=x; continue
        out.append(f"{st+1}" if st==pv else f"{st+1}-{pv+1}")
        if x is not None: st=pv=x
    return ",".join(out)
def _parts(cells, first):
    # first='r': group rows by identical column sets, merge consecutive rows
    a,b=(0,1) if first=='r' else (1,0)
    by={}
    for x in cells: by.setdefault(x[a],set()).add(x[b])
    keys=sorted(by); groups=[]
    for k in keys:
        if groups and groups[-1][1]==by[k] and groups[-1][0][-1]==k-1: groups[-1][0].append(k)
        else: groups.append([[k],by[k]])
    # merge non-consecutive rows with same set too
    merged=[]
    for ks,s in groups:
        for m in merged:
            if m[1]==s: m[0]+=ks; break
        else: merged.append([list(ks),s])
    res=[]
    for ks,s in merged:
        if first=='r': res.append(f"r{_runs(ks)}c{_runs(s)}")
        else: res.append(f"r{_runs(s)}c{_runs(ks)}")
    return res
def sc(cells):
    cells=list(cells)
    if not cells: return ""
    r=_parts(cells,'r'); c=_parts(cells,'c')
    best=r if len(r)<=len(c) else c
    return ", ".join(best)
if __name__=='__main__':
    print(sc([(1,9),(2,9),(3,9)]), sc([(3,8),(3,9)]), sc([(2,8),(2,9),(3,8),(3,9)]), sc([(1,9),(3,9)]), sc([(0,9),(1,9),(2,9),(2,10),(2,11),(3,11)]))
