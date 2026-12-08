from fractions import Fraction as F
from functools import cache
from math import prod
from random import Random


@cache
def box(v,cap):
    if not v:return 1
    a,*t=v;t=tuple(t)
    return max(k*box(t,cap-k*a) for k in range(1,(cap-sum(t))//a+1))


@cache
def choices(n):
    rows=[(a,) for a in range(n//2+1,n)]
    rows.extend((a,b) for a in range(1,n//2+1) for b in range(1,a+1)
                if 0<n-a-b<b)
    return rows


def paths():
    rng=Random(61059);tested=checks=terms=dimers=0
    for _ in range(1600):
        n=rng.randint(18,186);rem=n;heads=[]
        while choices(rem) and len(heads)<6:
            h=rng.choice(choices(rem));heads.append(h);rem-=sum(h)
        if len(heads)<2:continue
        tested+=1;dimers+=any(len(h)==2 for h in heads)
        v=sum(heads,())
        for m in range(1,1<<len(v)):
            tail=tuple(x for i,x in enumerate(v) if m>>i&1)
            real=box(tail,n)
            r=n;off=0
            for h in heads:
                if not all(m>>(off+i)&1 for i in range(len(h))):break
                off+=len(h);r-=sum(h);tail=tail[len(h):]
            assert box(tail,r)==real
            checks+=1
        remainder=n
        for a,h in enumerate(heads):
            if len(heads)<a+3:break
            remainder-=sum(h);later=remainder-sum(heads[a+1])
            rest=sum(heads[a+2:],())
            e=[1]+[0]*len(rest)
            for t in rest:
                for j in range(len(rest),0,-1):e[j]+=t*e[j-1]
            for j in range(1,len(rest)+1):
                assert e[j]<=A[j]*later**j;terms+=1
            assert all(sum(rest[:2*j])>=later*(1-F(1,2**j))
                       for j in range(1,len(rest)//2+1))
    return tested,dimers,checks,terms


A=[F(1),F(1)]
for j in range(2,65):A.append((A[-1]+A[-2]/4)/(2**j-1))
C=[k**k*a for k,a in enumerate(A)]


def series():
    assert sum(C[13:])<2*(C[12]+C[13])
    for k in range(14,130):
        b=F(3*k,2**k-1)+F(9*k*k,4*(2**k-1))
        assert b<F(1,4)
        if k<64:assert C[k]<=F(3*k,2**k-1)*C[k-1]+F(9*k*k,4*(2**k-1))*C[k-2]
    assert 600**100 < 139**100*3**139
    assert 4**100 * 39**100 * 2**39 > 200**100
    rho=F(1993880186,10**9)
    assert F(103036023,97183489)*(4/rho)**2<5
    assert (rho/2)**250 * 2 <1
    return rho


if __name__=="__main__":
    rho=series()
    print("canonical mixed/pure paths, containing dimers, exact peeling checks, tail moments:",paths())
    print("sparse-dimer rate bound:",rho,"times 2^(1/250) < 2")
