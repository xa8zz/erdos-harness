from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def escrow(seed):
    rng=Random(seed);m=12
    A=range(5);B=range(4);X=range(m);Z=range(7)
    keep={(a,b,z) for a,b,z in product(A,B,Z) if rng.randrange(5)>0}
    unit={(a,b,z):F(rng.randrange(1,24),31) for a,b,z in keep}
    old=[(a,b,x,z) for a,b,z in keep for x in X]
    eligible=set(old)
    ns=3+rng.randrange(3)
    haircut=F(9999,10000);surv=F(2,3)
    later=[F(rng.randrange(2,10),10) for _ in range(ns)]
    at_intro=prod(later)
    release=(1-haircut)*surv*at_intro*sum(unit[a,b,z] for a,b,x,z in old)
    delta=(1-haircut)*surv*at_intro/ns
    ranks=rng.sample(list(X),len(X))
    masks={(a,b):set(rng.sample(ranks,int(surv*m))) for a,b in product(A,B)}
    formal={t for t in eligible if t[2] in masks[t[:2]]}
    assert sum(unit[a,b,z] for a,b,x,z in formal)==surv*sum(unit[a,b,z] for a,b,x,z in old)
    ban={(a,b,x) for a,b,x in product(A,B,X) if rng.randrange(13)==0}
    live={t for t in formal if t[:3] not in ban}
    promised=F(0);incurred=F(0);bad=0
    for j in range(ns):
        D=prod(later[j+1:])
        for a in A:
            allb=sum(unit[aa,b,z]*D for aa,b,x,z in old if aa==a)
            fees={t:F(rng.randrange(4)*rng.randrange(3),7) for t in live if t[0]==a}
            wx=[sum(D*unit[aa,b,z]-fees[t] for t in live
                    for aa,b,xx,z in [t] if aa==a and xx==x) for x in X]
            peak=max(F(0),*wx)
            assert m*peak<=allb
            promised+=delta*allb;incurred+=delta*m*peak
            if m*peak>sum(D*unit[aa,b,z] for aa,b,x,z in live if aa==a):bad+=1
        live={t for t in live if rng.randrange(4)!=0}
    assert incurred<=promised<=release
    return bad


def reset():
    for D in (1,10,100,1000):
        xi=F(9999,10000)**D
        H=13;M=1000;K=4;g=F(1,200);b=F(1,10**9)
        v=2*b*xi**2;oldprod=F(1,10**3)
        T=v/g*(1/(1-v)+2*H)
        kap=F(K,2)*M/xi*T
        newS=H+2*oldprod/g
        full=oldprod*2*v/g
        assert kap<xi/4 and (M/xi*full+newS)/(xi-kap)<M/xi
    assert F(10000,9999)**7 < (1+F(3,1000))**4


if __name__=="__main__":
    neg=sum(escrow(i) for i in range(140));reset()
    print("140 hostile first-near inventories; concentrated post-sieve swap failures:",neg)
    print("four exact reset haircuts; honest denominator and terminal ν-cost bounds verified")
