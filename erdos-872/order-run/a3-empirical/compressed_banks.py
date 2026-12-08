"""Exact counterexamples to two arithmetic compressions of the all-divisor bank."""

from fractions import Fraction as Q
from math import isqrt


def divisors(x):
    ds={d for d in range(2,isqrt(x)+1) if x%d==0}
    return ds|{x//d for d in ds}


def check(n,F,opening,w,replies,want):
    D={x:divisors(x) for x in F}
    legal=lambda x,history:all(x%y and y%x for y in history)
    history,marks=[],set()
    for p,s in opening:
        assert p in F and legal(p,history);history.append(p);marks|=D[p]
        assert legal(s,history);history.append(s)
    F={x for x in F if legal(x,history)}
    before=sum(w(x,marks,D[x]) for x in F)
    gains=[]
    for p in F:
        new=marks|D[p]
        options=[]
        for s in replies:
            if not legal(s,history+[p]):continue
            live={x for x in F-{p} if x%s and s%x}
            options.append(1+(s in F)+sum(w(x,new,D[x]) for x in live)-before)
        gains.append(min(options))
    assert max(gains)==want,(max(gains),want)
    print(f"n={n}, {len(F)} live targets, best possible full-round bank change <= {want}")


def reciprocal():
    n=161
    primes=[p for p in range(2,n+1) if not divisors(p)]
    F={x for x in range(n//2+1,n+1) if all(x%(p*p) for p in primes)}
    check(n,F,[(143,2),(83,3)],lambda x,m,d:Q(1,1+len(d-m)),(5,7),Q(-1,6))


def coatoms():
    n=20000
    pairs={2:[(5,1999),(7,1427),(11,907),(13,769),(17,587),(19,523),(23,433),(29,337)],
           3:[(31,211),(37,179),(41,157),(43,151),(47,139),(53,113),(59,109),(61,107)]}
    F,C=set(),{}
    for p,arms in pairs.items():
        for a,b in arms:
            assert not divisors(a) and not divisors(b)
            t=p*a*b
            assert n//2<t<=n
            F.add(t);C[t]={p*a,p*b,a*b}
    check(n,F,[],lambda x,m,d:Q(1,2**len(C[x]-m)),(2,3),Q(-1,8))


if __name__=="__main__":
    reciprocal()
    coatoms()
