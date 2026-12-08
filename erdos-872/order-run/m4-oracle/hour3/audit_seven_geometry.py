from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import lcm,prod


def parts(n,h):
    if not n:yield ()
    else:
        for i in range(min(n,h),0,-1):
            for xs in parts(n-i,i):yield (i,)+xs


def ceilings():
    profiles=offers=0
    for d in range(1,34):
        scale=lcm(*range(1,d+1))*d**3
        for xs in parts(d,d):
            c=Counter(xs);sizes=sorted(c);ledger=Counter()
            for x in sizes:ledger[x]+=c[x]*(scale//(d//x))
            for k in (2,3):
                for zs in combinations(sizes,k):
                    ledger[sum(zs)]+=k**k*(scale//d**k)*prod(x*c[x]for x in zs)
            assert max(ledger.values())<=scale,(d,xs,ledger)
            profiles+=1;offers+=len(ledger)
            for t in range(1,d+1):
                s=(d+t-1)//t-1
                if not s:continue
                for k in range(1,s):
                    assert s*(d-k*t)**2<=(s-k)*d*d
    return profiles,offers


def price(xs,d,heads):
    out=F(1);Q=frozenset(range(heads))
    for j in (1,2,3):
        for s in combinations(range(len(xs)),j):
            if heads and Q.issubset(s):continue
            out/=1+F(j**j*prod(xs[i] for i in s),d**j)
    return out


def schur():
    tests=0
    H=price((4,2,1,1),8,0)
    for xs in parts(18,18):
        if max(xs)<=9 and sum(xs[:2])*4<=3*18 and sum(xs[:3])*8<=7*18:
            if len(xs)<=9:assert price(xs,18,0)<=H;tests+=1
        if 2<=len(xs)<=6:
            for nh in range(min(3,len(xs)-2)+1):
                i=nh;j=len(xs)-1
                ys=list(xs);ys[i]+=1;ys[j]-=1
                assert price(ys,18,nh)>=price(xs,18,nh)
                tests+=1
    return tests


def cones():
    N=1700;spf=list(range(N+1))
    for p in range(2,N+1):
        if spf[p]==p:
            for t in range(2*p,N+1,p):
                if spf[t]==t:spf[t]=p
    divs=[[]for _ in range(N+1)]
    for x in range(1,N+1):
        for y in range(x,N+1,x):divs[y].append(x)
    events=close=0
    from math import gcd
    for n in list(range(16,142))+[379,775,1217,1700]:
        roots=[t for t in range(2,n+1)if t*spf[t]>n and all(z==1 or z==t or z*spf[z]<=n for z in divs[t])]
        rootset=set(roots)
        cone=[next((r for r in divs[t]if r in rootset),None)for t in range(n+1)]
        for t,r in enumerate(cone):
            if not r:continue
            for x in divs[t]:
                if x==1 or cone[x]:continue
                events+=1;assert x<r
                if r*r<n*x:
                    g=gcd(r,x);z=x//g;close+=1
                    assert spf[r//g]==r//g and n*x*x<x*z*r*r and x*z*r<=n*x
    return events,close


if __name__=="__main__":
    print("integer donor profiles and exact band ledgers",ceilings())
    print("Schur transfers and rank-four comparisons",schur())
    print("actual root/exterior/shared donor events and near-root resonances",cones())
