import sys; sys.path.insert(0,'/home/claude/sb')
from build_k import Builder, RULE, LEVEL, LEVN
from engine_k import capacity
from short import sc
def cell(x): return f"r{x[0]+1}c{x[1]+1}"
class ShortBuilder(Builder):
    def g(self, gid, cap=False):
        k,v=gid
        t=f"row {v+1}" if k=='row' else f"column {v+1}" if k=='col' else self.names[v]
        return t[0].upper()+t[1:] if cap else t
    def pcs(self, T): return " ".join(f"[{sc(p)}]" for p in sorted(T,key=min))
    def text(self, steps):
        s0,s=steps[0]; t=s['tech']
        if t in ('single','forced'):
            gid=s['group']; G=self.g(gid,True)
            if t=='single':
                pl=[st['place'] for _,st in steps]
                return f"{G}: last open cell{'s' if len(pl)>1 else ''} " + ", ".join(f"**{cell(x)}**" for x in pl) + "."
            txt=f"{G} needs {s['need']}. Pieces {self.pcs(s['tiling'])}: lone cell **{cell(s['place'])}**."
            for s1,st1 in steps[1:]:
                if st1['tech']=='single': txt+=f" Then last cell **{cell(st1['place'])}**."
                else: txt+=f" Then {self.pcs(st1['tiling'])}: **{cell(st1['place'])}**."
            return txt
        if t in ('exclusion','shape','pressured'):
            gid=s['group']; G=self.g(gid,True)
            dead=sorted(set().union(*[st['dead'] for _,st in steps]))
            nd=s0.need(gid); lefts=s['left']
            who=" or ".join(f"**{cell(x)}**" for x in dead)
            if lefts:
                cap=capacity(s0,lefts,use_caps=False)
                res=f"would leave only {sc(lefts)} (room for {cap})"
            else: res="would block all of them"
            return f"{G} needs {nd} in {sc(s['key'])}. A star on {who} {res}: X."
        if t in ('regioninline','lineinregion'):
            kind,L=s['lines']; line=f"{'row' if kind=='row' else 'column'} {L[0]+1}"
            nm=self.names[s['regs'][0]]
            if t=='regioninline':
                return f"{nm[0].upper()+nm[1:]} lies in {line}, and both need {s['need']}: the rest of {line} gets an X ({sc(s['dead'])})."
            return f"{line[0].upper()+line[1:]} lies in {nm}, and both need {s['need']}: {nm}'s other cells get an X ({sc(s['dead'])})."
        return f"{RULE[t]}: X on {sc(s['dead'])}."
