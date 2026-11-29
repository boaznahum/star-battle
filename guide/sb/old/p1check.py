import sys; import _sb
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'p1.py')).read().split("print()")[0].replace('print(','(lambda *a,**k:None)('))
def rc(x): return f"r{x[0]+1}c{x[1]+1}"
s0=log[17][0]
for r in (1,2,3): print('row',r+1,'need',s0.need(('row',r)),[rc(x)+s0.b.col(x) for x in sorted(s0.open(('row',r)))])
for R in 'PG': print(R,'need',s0.need(('reg',R)),[rc(x) for x in sorted(s0.open(('reg',R)))])
print('row5 at step19',[rc(x) for x in sorted(log[18][0].open(('row',4)))])
