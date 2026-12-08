from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def thresholds():
    q, cap, d = 10, 2, F(1,100)
    levels = map(F, (1,2,3,6,10))
    n = 0
    for vals in combinations_with_replacement(levels, q):
        s = max(vals, key=lambda v: sum(x for x in vals if x<=v)/v)
        l,h = (1+2*d)*s,(1+3*d)*s
        cuts = sorted({l,h,*[x for x in vals if l<x<h]})
        lo,hi = max(zip(cuts,cuts[1:]), key=lambda z:z[1]-z[0])
        tau = (lo+hi)/2
        g = d/(8*(q+1))
        assert all(x <= (1-g)*tau or x >= (1+g)*tau for x in vals)
        assert sum(x for x in vals if x<tau) >= (1+d)*cap*tau
        n += 1
    print("independent threshold histograms",n)


def pairs():
    groups=((0,1),(2,3),(4,5),(6,7))
    edges=[set(x) for x in product(*groups[:3]) if sum(x)%3!=0]
    marked=set(range(6))
    # Common integer denominator 12 for the actual exposures.
    w=[12,12,18,18,3,3,15,15]
    B=[2]*6+[3]*2
    p=[12*a//(k+1) for a,k in zip(w,B)]
    s=[a*k for a,k in zip(p,B)]
    high={i for i,x in enumerate(s) if x>80}
    d1=max(sum(x in e for e in edges) for x in range(8))
    # Raw potential scaled by 8. Raw activation price 1/(8*d1).
    def potential(a,z):
        return sum(2**(3-len((e&high)-a)) for e in edges if not e&z)
    checks=0
    universe=set(range(8))
    for state in product(range(3), repeat=8):
        a={i for i,k in enumerate(state) if k==1}
        z={i for i,k in enumerate(state) if k==2}
        free=universe-a-z
        candidates=free&high
        if not candidates:
            continue
        v0=potential(a,z)
        gain=lambda x:potential(a|{x},z)-v0
        v=max(candidates, key=lambda x:8*d1*s[x]+gain(x))
        group=next(set(g) for g in groups if v in g)
        own=(group&free) if len(group&free)==B[v] else {v}
        gross=sum(p[i] for i in own)
        fallback=max(0,s[v]-gross)
        assert not ((own&marked)-high)
        for extra in [set(),*((({i}) for i in (free-own)&high))]:
            after=a|own|extra
            for hit in free-after:
                change=potential(after,z|{hit})-v0
                pair_error=sum(sum(x in e and hit in e for e in edges) for x in (own|extra))
                assert 8*d1*(gross-s[hit]+fallback)+change+8*pair_error>=0
                checks+=1
    print("mixed-cap, high/low/outside paired inequalities",checks)


if __name__=="__main__":
    thresholds()
    pairs()
