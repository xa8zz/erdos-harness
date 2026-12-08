import gzip,json,math
from pathlib import Path
from fractions import Fraction
from sys import argv

h=Path(argv[1])/"highshapes-banked.json.gz"
ts=json.load(gzip.open(h))["types"]

def feasible(t):
    g,r,u,*a=t
    Q=10**12;rows=[]
    # Unknowns are atom costs times Q, continuous: exact Fourier elimination.
    def push(vec,b):rows.append((tuple(vec),int(b)))
    for i in range(r):
        x=[0]*r;x[i]=-1;push(x,-1000*a[i])
        if i+1<r:
            x[i+1]=1;push(x,-1)
            push([1]*i+[2]+[0]*(r-i-1),Q-1)
    push([1]+[0]*(r-1),(g+1)*Q//12-1)
    push([-1]+[0]*(r-1),-((g*Q+11)//12)-1)
    push([1]*r,Q-max(1,1000*u));push([-1]*(r-1)+[-2],-Q-1)
    while rows[0][0]:
        plus=[(a,b) for a,b in rows if a[-1]>0]
        minus=[(a,b) for a,b in rows if a[-1]<0]
        new=[(a[:-1],b) for a,b in rows if not a[-1]]
        for a,b in plus:
            for c,d in minus:
                m=a[-1];n=-c[-1]
                new.append((tuple(n*x+m*y for x,y in zip(a[:-1],c[:-1])),n*b+m*d))
        best={}
        for a,b in new:
            gd=math.gcd(*a) if a else 0
            if not gd:
                if b<0:return False
                continue
            a=tuple(x//gd for x in a);b=Fraction(b,gd)
            best[a]=min(best.get(a,b),b)
        if not best:return True
        rows=list(best.items())
    return True

fail=[(i,t) for i,t in enumerate(ts) if not feasible(t)]
print(len(ts),"actual positive-width typed future LP systems;",len(fail),"failed",fail[:3])
assert not fail
