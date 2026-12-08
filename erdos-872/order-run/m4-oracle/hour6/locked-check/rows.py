from fractions import Fraction as F
from pathlib import Path
from sys import argv
Q=10**12
m=[list(map(int,s.split())) for s in Path(argv[1]).read_text().splitlines()]
n=len(m)
assert len(m)>0 and all(len(row)==n and min(row)>=0 for row in m)
v=[Q]*n
for _ in range(36):
    y=[sum(a*b for a,b in zip(row,v)) for row in m]
    hi=max(y);v=[max(1,a*Q//hi) for a in y]
rows=[(j,s,sum(a*b for a,b in zip(v,row))) for j,(row,s) in enumerate(zip(m,v))]
r=max((F(z,Q*s),j) for j,s,z in rows)
print('rows',n,'maximum',r,float(r[0]),'positive vector',min(v),'to',max(v))
Path(argv[1]+'.witness').write_text(''.join(f'{a},{b},{c}\n' for a,b,c in rows))
assert r[0]<2
