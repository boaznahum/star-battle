import re
NUM=r"\d+(?:[–-]\d+)?(?:(?:, | and | or )\d+(?:[–-]\d+)?)*"
def nums(s):
    out=[]
    for part in re.split(r", | and | or ",s):
        if re.search(r"[–-]",part):
            a,b=re.split(r"[–-]",part); out+=list(range(int(a),int(b)+1))
        else: out.append(int(part))
    return out
def rng(v):
    v=sorted(set(v)); o=[]; st=pv=v[0]
    for x in v[1:]+[None]:
        if x is not None and x==pv+1: pv=x; continue
        o.append(f"{st}" if st==pv else f"{st}-{pv}")
        if x is not None: st=pv=x
    return ",".join(o)
A=re.compile(rf"\b[Rr]ows? ({NUM}), columns? ({NUM})(?!\d)")
B=re.compile(rf"\b[Cc]olumns? ({NUM}), rows? ({NUM})(?!\d)(?!, columns?)")
C=re.compile(rf"\b[Rr]ows? ({NUM}) of column (\d+)")
def convert(t):
    t=A.sub(lambda m:f"r{rng(nums(m.group(1)))}c{rng(nums(m.group(2)))}",t)
    t=C.sub(lambda m:f"r{rng(nums(m.group(1)))}c{m.group(2)}",t)
    t=B.sub(lambda m:f"r{rng(nums(m.group(2)))}c{rng(nums(m.group(1)))}",t)
    return t
if __name__=='__main__':
    for s in ["row 8, columns 3 and 10 get","Rows 3, 4, 9 and 10 of column 3 get","column 10, rows 1–3; column 11, row 3","rows 6–7, columns 7–8","row 10, columns 7, 9 and 10","in columns 1–4, row 5, column 4 (teal)","rows 2 and 3, column 4"]:
        print(s,'->',convert(s))
