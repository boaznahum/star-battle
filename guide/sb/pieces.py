"""Counting with pieces (Boaz's idea, 2026-11-25): in the N-block, a region with an exact tiling
(as many pieces as its need) may be counted as its pieces, each holding exactly 1 star."""
import sys, itertools; sys.path.insert(0, '/home/claude/sb')
from engine_k import *
from engine_k import _free

def exact_pieces(st, R):
    s = st.open(('reg', R)); nd = st.need(('reg', R))
    if nd <= 0 or not s: return None
    for T in tilings(s, st.b.n, nd):
        if len(T) == nd: return [frozenset(p) for p in T]
    return None

def rule_nblock_pieces(st, maxN=4):
    b = st.b
    P = {R: exact_pieces(st, R) for R in b.regs}
    for kind in ('row', 'col'):
        idx = 0 if kind == 'row' else 1
        for N in range(1, maxN + 1):
            for L in itertools.combinations(_free(st, kind), N):
                inL = lambda x: x[idx] in L
                cells = {x for x in st.cand if inL(x)}
                S = sum(st.need(g_lines(kind, i)) for i in L)
                touched = {b.col(x) for x in cells}
                # block takes all: each touched region counted whole, or by its pieces that touch the block
                groups = []; tot = 0; used_piece = False
                for R in touched:
                    whole = st.need(('reg', R))
                    pcs = [p for p in (P[R] or []) if any(inL(x) for x in p)]
                    if P[R] and len(pcs) < whole:
                        groups.append(('pieces', R, pcs)); tot += len(pcs); used_piece = True
                    else:
                        groups.append(('whole', R, st.open(('reg', R)))); tot += whole
                if used_piece and tot == S:
                    dead = set()
                    for kind2, R, g in groups:
                        cs = set().union(*g) if kind2 == 'pieces' else g
                        dead |= {x for x in cs if not inL(x)}
                    if dead:
                        return dict(tech='nblockpieces', how='block takes all', lines=(kind, L), groups=groups, dead=dead, need=S)
                # regions fill all: whole regions enclosed, plus enclosed pieces of other regions
                enc = 0; used_piece = False; mine = set()
                for R in b.regs:
                    o = st.open(('reg', R))
                    if st.need(('reg', R)) <= 0 or not o: continue
                    if all(inL(x) for x in o): enc += st.need(('reg', R)); mine |= o
                    elif P[R]:
                        for p in P[R]:
                            if all(inL(x) for x in p): enc += 1; mine |= p; used_piece = True
                if used_piece and enc == S:
                    dead = cells - mine
                    if dead:
                        return dict(tech='nblockpieces', how='regions fill all', lines=(kind, L), dead=dead, need=S)
    return None
