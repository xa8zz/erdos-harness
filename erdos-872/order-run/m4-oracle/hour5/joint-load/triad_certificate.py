"""Construct the five-label augment-only certificates from PROOF.md."""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from random import Random
import sys

SUPPORTS = ((1, 2), (0, 2, 3), (0, 1, 4))


def certificate(h, a, b, x, y, z, p, q):
    """Return additions on (B1,B2,B3,A2,A3) for each support."""
    if y > z:
        branch, adds = certificate(h, b, a, x, z, y, q, p)
        flip = lambda v: (v[0], v[2], v[1], v[4], v[3])
        return branch, tuple(flip(adds[i]) for i in (0, 2, 1))
    R = a * p + b * q
    if R >= a * x:
        return '3a', ((0, x, 0, 0, 0), (y, 0, 0, y + b*q//a, 0),
                      (z, 0, 0, 0, z + a*p//b))
    if x >= p + q:
        one = (0, p, q, 0, 0)
        if z >= p:
            return '3b.i', (one, (y, 0, 0, y, 0), (z-p, p, 0, 0, z))
        m = min(y, q)
        return '3b.ii', (one, (y-m, 0, m, y, 0), (0, z, 0, 0, z))
    K = x-p
    assert 0 < K < q and b*q < a*K
    m = min(y, K)
    if y >= K:
        branch, j = '3c.i', 0
    elif z >= p:
        branch, j = '3c.ii', p
    else:
        branch, j = '3c.iii', z
    return branch, ((0, p, K, 0, 0), (y-m, 0, m, y, 0),
                    (z-j, j, 0, 0, z + (a*(p-j))//b))


def verify(h, a, b, x, y, z, p, q):
    weights = (h, h+a, h+b, a, b)
    counts = (x, y, z, p, q)
    budget = sum(w*k for w,k in zip(weights,counts))
    branch, adds = certificate(h,a,b,x,y,z,p,q)
    load = Q(0)
    for supp, gain in zip(SUPPORTS, adds):
        assert all(isinstance(k,int) and k>=0 for k in gain)
        assert not any(gain[i] for i in range(5) if i not in supp)
        n = tuple(counts[i]+gain[i] for i in supp)
        cost = sum(weights[i]*k for i,k in zip(supp,n))
        assert cost <= budget, (branch,cost,budget,h,a,b,counts,adds)
        load += Q(prod(counts[i] for i in supp), prod(n))
    assert load <= 1, (branch,load,h,a,b,counts,adds)
    return branch, load


def run(n):
    r=Random(872); branches=Counter(); peak=Q(0)
    for i in range(n):
        count_kind=r.randrange(3)
        if count_kind==0: counts=[r.randint(1,10) for _ in range(5)]
        elif count_kind==1: counts=[r.randint(1,10000) for _ in range(5)]
        else: counts=[r.choice([1,1,2,3,5,10,50,1000,1000000]) for _ in range(5)]
        if i%2: h,a,b=[Q(r.randint(1,1000),r.randint(1,1000)) for _ in range(3)]
        else: h,a,b=[r.randint(1,1000) for _ in range(3)]
        branch,load=verify(h,a,b,*counts)
        branches[branch]+=1
        peak=max(peak,load)
    print(n, 'exact certificates verified; max certificate load:',peak)
    print('branches:',dict(sorted(branches.items())))

if __name__=='__main__': run(int(sys.argv[1]) if len(sys.argv)>1 else 10000)
