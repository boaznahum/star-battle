import itertools
def touch(a,b): return a!=b and abs(a[0]-b[0])<=1 and abs(a[1]-b[1])<=1
S={
 '1x3':[(0,0),(0,1),(0,2)],
 '1x4 (I)':[(0,0),(0,1),(0,2),(0,3)],
 '1x5':[(0,i) for i in range(5)],
 'S/Z':[(0,0),(1,0),(1,1),(2,1)],
 'L':[(0,0),(1,0),(2,0),(2,1)],
 'T':[(0,0),(0,1),(0,2),(1,1)],
 'O 2x2':[(0,0),(0,1),(1,0),(1,1)],
 '2x3':[(r,c) for r in range(2) for c in range(3)],
 'P pentomino':[(0,0),(0,1),(1,0),(1,1),(2,0)],
 'U':[(0,0),(1,0),(1,1),(1,2),(0,2)],
 'plus':[(0,1),(1,0),(1,1),(1,2),(2,1)],
}
for name,cells in S.items():
    pl=[p for p in itertools.combinations(cells,2) if not touch(*p)]
    if not pl: print(name,'CANNOT hold 2'); continue
    always=set(cells); never=set(cells)
    for p in pl: always&=set(p); never-=set(p)
    print(f"{name:12} placements={len(pl):2} always_star={sorted(always)} never={sorted(never)}")
