from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random

from global_triples import h4


def budget(values, m):
    groups = {x:values.count(x) for x in set(values)}
    d = {}
    for k in (1,2,3):
        for es in combinations(groups,k):
            t = sum(es)
            g = F(1,m//t) if k==1 else F(k**k*prod(es),m**k)
            d[t] = d.get(t,0)+g*prod(groups[x] for x in es)
    assert all(x<=1 for x in d.values())


def coupon(x, heads, exact):
    ans=F(1)
    for n in (1,2,3):
        for ix in combinations(range(len(x)), n):
            if set(range(heads)).issubset(ix):
                continue
            y=prod(x[j] for j in ix)
            g=F(1,1//y) if n==1 and ix[0]<exact and y else n**n*y
            ans /= 1+g
    return ans


def check():
    count=0
    def visit(v,R,lo,m):
        nonlocal count
        if v:
            budget(v,m);count+=1
        for i in range(lo,R+1):
            visit(v+[i],R-i,i,m)
    for m in [12,19,26]:
        visit([],m,1,m)
    rng=Random(782)
    comp=0
    for _ in range(900):
        parts=sorted([rng.randrange(1,21) for j in range(rng.randrange(4,10))],reverse=True)
        x=[F(t,sum(parts)) for t in parts]
        s=F()
        for i,a in enumerate(x):
            s+=a
            if a>1-s:
                break
        heads=i+1
        if heads < 2:
            continue
        actual=coupon(x,heads,len(x))
        u=sum(x[heads:],F())
        if heads>=4:
            assert actual<=h4()
        elif heads==3:
            assert actual<=coupon(x[:3]+[u],3,3)
        else:
            S=F()
            for k,v in enumerate(x[heads:]):
                S+=v
                if v>u-S:
                    break
            single=x[heads:heads+1]
            if single and 2*single[0]>u:
                fake=x[:2]+single+[u-single[0]]
                assert actual<=coupon(fake,2,3)
            else:
                assert actual<=coupon(x[:2]+[u/2,u/2],2,2)
        comp+=1
    return count,comp


if __name__=="__main__":
    n,m=check()
    print(f"{n} exact integer donor budgets including multiplicities; {m} rational profile majorizations")
