from fractions import Fraction as F
from pathlib import Path
from array import array
from math import isqrt
from sys import argv

Q=10**9
a=array('q'); data=Path(argv[1]+'.mat').read_bytes(); a.frombytes(data)
n=isqrt(len(a))
assert n*n==len(a) and min(a)>=0
rows=[tuple(map(int,l.split(','))) for l in Path(argv[1]+'.csv').read_text().splitlines()]
w=[0]*n
for i,v,_,_ in rows:w[i]=v
assert len(w)==n
z=[]
for j in range(n):
    s=sum(p*q for p,q in zip(w,a[j*n:(j+1)*n]))
    z.append(s)
for i,v,q,k in rows:assert z[i]==q and q//v==k
result=min((F(y,v*Q),i) for i,(v,y) in enumerate(zip(w,z)) if v)
print('all',n,'rows reread; sharp exact inequality',result)
assert result[0]>2
if n==1008:assert result[0]>F(40148297854739415057,20000000000000000000)
c=[F(1),F(1)]
for k in range(2,35):c.append((c[-1]+c[-2]/4)/(2**k-1))
assert 2*13+1<2**13
assert F(3*14,2**14-1)+F(9*14**2,4*(2**14-1))<F(1,4)
assert all((k+1)**2*(2**k-1)<k*k*(2**(k+1)-1) for k in range(14,60))
