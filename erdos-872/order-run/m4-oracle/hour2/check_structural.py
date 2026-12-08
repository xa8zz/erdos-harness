from functools import cache
from itertools import product
from pathlib import Path
from random import Random
import csv
from check_starter_bridge import bits,oracle


def arena(n,w,rule):
    a=list(range(2,n+1))
    ds=[sum(1<<j for j,y in enumerate(a) if y!=x and x%y==0)for x in a]
    up=[sum(1<<j for j,y in enumerate(a) if y!=x and y%x==0)for x in a]
    nb=[d|u|1<<i for i,(u,d)in enumerate(zip(up,ds))]
    def moves(m,s):
        if not s or rule=="none":return list(bits(m))
        mins=[i for i in bits(m) if not(ds[i]&m)]
        if rule=="min":return mins
        p,k=rule.split(":");k=int(k)
        neutral=0
        for i in bits(m):
            c=nb[i]&m
            if all(nb[j]&m==c for j in bits(c)):neutral|=c
        active=m&~neutral
        mx=sum(1<<i for i in bits(active) if not(up[i]&active))
        excl=sum(1<<i for i in bits(mx) if (ds[i]&active).bit_count()==1)
        ref={"u":active,"m":mx,"e":excl}[p]
        scores={i:(up[i]&ref).bit_count() for i in mins if active>>i&1}
        vals=sorted(set(scores.values()),reverse=True)[:k]
        return [i for i in mins if neutral>>i&1 or scores[i] in vals]
    @cache
    def V(m,s):
        return (min if s else max)(w[i]+V(m&~nb[i],not s) for i in moves(m,s)) if m else 0
    def opt(m,s):
        x=V(m,s)
        return [i+2 for i in moves(m,s) if w[i]+V(m&~nb[i],not s)==x]
    def pos(seq):
        m=(1<<len(a))-1
        for v in seq:
            assert m>>(v-2)&1;m&=~nb[v-2]
        return m
    return V,opt,pos


def book():
    full,p,loc=arena(30,[1]*29,"none")
    ms,q,_=arena(30,[1]*29,"min")
    seq=[18,4,25,11,14]
    for j,x in enumerate(seq):assert x in p(loc(seq[:j]),bool(j%2))
    assert 11 in p(loc(seq[:3]),True) and q(loc(seq[:3]),True)==[7]
    assert p(loc(seq),True)==[30] and (full(loc(seq),True),ms(loc(seq),True))==(8,9)
    print("n=30 perfect-play fork: unrestricted minima 7,11; min-only requires 7")
    w=[int(x//(x&-x) in [3,5])for x in range(2,26)]
    f1,_,p1=arena(25,w,"none");f2,_,_=arena(25,w,"min")
    assert (f1(p1([]),True),f2(p1([]),True))==(1,2)
    print("n=25 nonuniform dyadic colors minimum-S counter: 1 vs 2")


def tiers():
    root=Path(__file__).resolve().parent
    rows=list(csv.DictReader(open(root/"frontier-small.csv")));count=0
    for r in rows:
        n=int(r["n"])
        if n not in [8,16,20,25,27]:continue
        v,_,pos=arena(n,[1]*(n-1),r["rule"])
        assert (v(pos([]),False),v(pos([]),True))==(int(r["L_P"]),int(r["L_S"]))
        v.cache_clear();count+=2
    print("raw tier-restricted starter comparisons",count)


def rough():
    rng=Random(87223);count=0
    for n in range(2,24):
        full=list(range(2,n+1))
        for ps in [{2,3},{3,7},{2,5,7}]:
            rough=[i for i in full if all(i%p for p in ps)]
            W={i:rng.randrange(2) for i in rough}
            f,_,_=oracle(full,[W.get(i,0) for i in full]);g,_,_=oracle(rough,[W[i] for i in rough])
            for s in (False,True):
                assert f((1<<len(full))-1,s)==g((1<<len(rough))-1,s);count+=1
            f.cache_clear();g.cache_clear()
    print("multi-prime retractions, both starters",count)


if __name__=="__main__":book();tiers();rough()
