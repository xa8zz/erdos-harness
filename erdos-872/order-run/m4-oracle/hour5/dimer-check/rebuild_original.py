from fractions import Fraction as F
from pathlib import Path
from sys import argv

Q=10**10
precision=Q**2
g,m,p,h=160,5,10,6
def ceil(x):return -(-x.numerator//x.denominator)
def primitive_ceil(n):
    if not n:return 0
    x=F(n,Q)
    lhs=precision**100*x.numerator**39
    den=x.denominator**39
    lo,hi=0,precision
    while hi-lo>1:
        j=(hi+lo)//2
        if j**100*den>=lhs:hi=j
        else:lo=j
    return hi

if argv[1]=='input':
    print(g,m,p,h)
    a=[F(1),F(1)]
    for k in range(2,14):a.append((a[-1]+a[-2]/4)/(2**k-1))
    ck=[a[k]*k**k for k in range(1,14)]
    ck[-1]=2*(ck[-2]+ck[-1])
    print(*map(lambda x:ceil(Q*x),ck))
    w=g*m
    for cap in (2,3):
        z=[Q*j**3//(cap*w**3) for j in range(w+1)]
        y=list(map(primitive_ceil,z))
        for i in range(w):
            mm=Q*100*max(0,y[i+1]-1-y[i])//(39*precision)
            print(z[i],z[i+1],mm)
else:
    mat=[list(map(int,s.split())) for s in Path(argv[1]).read_text().splitlines()]
    assert len(mat)==2*g and all(len(r)==2*g and min(r)>=0 for r in mat)
    x=[Q]*len(mat)
    for _ in range(22):
        y=[sum(a*b for a,b in zip(row,x)) for row in mat]
        den=max(y)
        x=[v*Q//den for v in y]
    target=F(40148297854739415057,20000000000000000000)
    rows=[]
    for i,row in enumerate(mat):
        z=sum(a*b for a,b in zip(row,x))
        assert z*target.denominator>=target.numerator*Q*x[i]
        rows.append((i,x[i],z))
    least=min((F(z,Q*f),i) for i,f,z in rows if f)
    assert least[0]==target
    print(least, sum(v>0 for v in x), "of",len(rows))
    Path('original-witness.csv').write_text(''.join(f'{i},{v},{z}\n' for i,v,z in rows))
