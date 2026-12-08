"""Directed fresh-block amplitudes at c=2/3 and an arithmetic restart counterexample."""

from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod


S = 10**12


def step(z, q, lower):
    cuberoot = 23811 if lower else 23812
    assert 2*23811**3 < 27*10**12 < 2*23812**3
    x = z if lower else z+1
    a, b = S*cuberoot*2*q**3, 10000*q*(2*q**3-x**3)
    return a//b if lower else (a+b-1)//b


def div(a, b, lower):
    return a//b if lower else (a+b-1)//b


@lru_cache(maxsize=None)
def single(x, z, lower):
    if not x:
        return S
    k = (z-int(lower))//x
    return div(S*k, k+1, lower)


@lru_cache(maxsize=None)
def pair(x, y, z, lower):
    if not x or not y:
        return S
    if x < y:
        x, y = y, x
    t = z-int(lower)
    if t//x < 100:
        k = max((i*((t-i*x)//y) for i in range(1, (t-y)//x+1)), default=0)
    elif lower:
        k = max((i*((t-i*x)//y) for i in {1, t//(2*x), t//(2*x)+1} if i*x+y<=t), default=0)
    else:
        k = z*z//(4*x*y)
    return div(S*k, k+1, lower)


def amplitude(d, q, lower):
    k = 2*q**3
    acc = 0
    weights = [step(i, q, lower) for i in range(q)]
    for inds in product(range(q), repeat=d):
        lo = [i**3 for i in inds]
        hi = [(i+1)**3 for i in inds]
        a, b = (hi, lo) if lower else (lo, hi)
        w = prod(weights[i] for i in inds)
        for i in range(d-1):
            x = a[i]*(k-b[i+1])
            w = div(w*single(x, k*k, lower), S, lower)
            if i+2 < d:
                y = a[i]*a[i+1]*(k-b[i+2])
                w = div(w*single(y, k**3, lower), S, lower)
                w = div(w*pair(k*x, y, k**3, lower), S, lower)
        acc += w
    return div(acc, S**(d-1) * 2**d, lower)


def counterexample():
    def prime(x):
        return x >= 2 and all(x%d for d in range(2, isqrt(x)+1))

    r, s, pivots = 50_021, 179, [3, 5, 7, 11, 13]
    n = 150*r*s
    assert all(prime(h) for h in [r, s, *pivots])
    assert r*r>n and r*s*s>n
    pairs = [a*b for a,b in combinations(pivots, 2)]
    assert r*s*max(pairs)<=n
    seeds = [r*s, *(r*x for x in pivots), *(s*x for x in pairs)]
    sguards, dcarriers = [], []
    dummy = n//2
    labels = {r, s, *pivots}
    for seed in seeds:
        z = next(i for i in range(n//(2*seed)+1,n//seed+1) if i not in labels and prime(i))
        v = seed*z
        assert n//2<v<=n and v not in dcarriers and all(v%u for u in sguards)
        dcarriers.append(v)
        dummy = next(z for z in range(dummy+1,n) if prime(z) and z not in dcarriers)
        sguards.append(dummy)
    for x in pairs:
        dummy = next(z for z in range(dummy+1,n) if prime(z) and z not in dcarriers)
        dcarriers.append(dummy)
        v = r*x
        assert all(v%u for u in sguards) and all(d%v for d in dcarriers)
        assert all(any(d%(v//z)==0 for d in dcarriers) for z in labels if v%z==0)
        sguards.append(v)
    def down(y):
        return any(d%y==0 for d in dcarriers)
    def up(y):
        return any(y%u==0 for u in sguards)
    assert down(r*s) and all(down(s*x) for x in pairs) and all(down(r*x) for x in pivots)
    assert all(not down(r*s*p) and not up(r*s*p) for p in pivots)
    assert all(up(r*s*x) for x in pairs)
    return len(pivots), len(pairs)


if __name__ == "__main__":
    for d in [1, 2, 3]:
        bounds = [amplitude(d, 24, lower) for lower in [True, False]]
        print(f"d={d} Z_d(2/3)/2^d enclosure: [{bounds[0]}/{S}, {bounds[1]}/{S}]")
    m, e = counterexample()
    print("endpoint-legal two-root seam: root down, all opposite coatoms down,",
          m, "single extensions live,", e, "double extensions forbidden")
