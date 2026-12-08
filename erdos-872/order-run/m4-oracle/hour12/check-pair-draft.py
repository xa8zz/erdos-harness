from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, isqrt, prod
from random import Random
from sys import setrecursionlimit


def target(m):
    q, r = divmod(m, 3)
    return (q*q, q*(q+1), (q+1)**2)[r]


def physical(n, pts):
    down = [sum(1 << (j-2) for j in range(2, i+1) if i % j == 0) for i in range(2, n+1)]
    up = [sum(1 << (j-2) for j in range(i, n+1, i)) for i in range(2, n+1)]
    mark = sum(1 << (i*j-2) for i, j in combinations(pts, 2))

    @cache
    def value(s, short):
        if not s:
            return 0
        if short:
            return min(value(s & ~up[i], False) for i, d in enumerate(down) if s & d == 1 << i)
        return max((s & d & mark).bit_count()+value(s & ~d, True)
                   for i, d in enumerate(down) if s & up[i] == 1 << i)

    s = (1 << (n-1))-1
    m = len(pts)
    assert value(s, False) == target(m)
    assert value(s, True) == target(max(0, m-1))
    count = value.cache_info().currsize
    value.cache_clear()
    return count


def small_boards():
    sizes = states = 0
    for n in (10, 12, 15, 18, 21, 24, 27):
        for m in (2, 3):
            for pts in combinations((2, 3, 5, 7, 11), m):
                if prod(pts[-2:]) <= n and (m < 3 or prod(pts[:3]) > n):
                    states += physical(n, pts)
                    sizes += 1
    return sizes, states


@cache
def stock(u, d, ready, short):
    if u == 0:
        return (ready+int(not short))//2
    if short:
        values = [stock(u-1, d, ready, False)]
        if ready:
            values.append(stock(u, d, ready-1, False))
        return min(values)
    values = [stock(u-1, d+1, ready+d, True)]
    if u >= 2:
        values.append(1+stock(u-2, d+2, ready+2*d, True))
    if d:
        values.append(1+stock(u-1, d+1, ready+d-1, True))
    if ready:
        values.append(1+stock(u, d, ready-1, True))
    return max(values)


def projected():
    top = 48
    setrecursionlimit(4*comb(top+1, 2)+100)
    for m in range(top+1):
        assert stock(m, 0, 0, False) == target(m)
        assert stock(m, 0, 0, True) == target(max(0, m-1))
    compare = 0
    for u in range(2, 11):
        for d in range(1, 11):
            for e in range(comb(d, 2)+1):
                assert stock(u, d, e, True) == stock(u-1, d, e, False)
                assert stock(u, d, e, False) == 1+stock(u-2, d+2, e+2*d, True)
                compare += 2
    return stock.cache_info().currsize, compare


def physical_prep():
    n = 1271
    primes = [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]
    pts = [17, 19, 23, 29, 31]
    alive = set(range(2, n+1))
    assert prod(pts[-2:]) <= n < prod(pts[:3])
    for p in pts:
        h = next(h for h in primes if h not in pts and n//2 < p*h <= n)
        v = p*h
        assert v in alive and not any(k != v and k % v == 0 for k in alive)
        alive -= {k for k in alive if v % k == 0}
        d = next(k for k in primes if k in alive and k > n//2)
        assert not any(k != d and d % k == 0 for k in alive)
        alive -= {k for k in alive if k % d == 0}
    assert not set(pts) & alive
    edges = {i*j for i, j in combinations(pts, 2)}
    assert edges <= alive
    pcount = 0
    for turn in range(len(edges)):
        e = next(iter(edges & alive))
        if turn % 2:
            assert not any(k != e and e % k == 0 for k in alive)
            alive -= {k for k in alive if k % e == 0}
        else:
            v = max(k for k in alive if k % e == 0)
            assert sum(v % k == 0 for k in edges) == 1
            alive -= {k for k in alive if v % k == 0}
            pcount += 1
    assert pcount == (len(edges)+1)//2
    return len(pts), len(edges)


def threshold_samples():
    rng = Random(872)
    count = 0
    for trial in range(96):
        m, ntype = rng.choice((6, 7, 8, 9)), 3
        typ = [rng.randrange(ntype) for _ in range(m)]
        weight = [rng.randrange(1, 14) for _ in range(m)]
        delta = max(weight)
        second = [F(0)]*ntype
        mean = [F(0)]*ntype
        def path(pool, aa, ss, sample, mass, last):
            nonlocal count
            if not pool:
                for i in range(ntype):
                    assert sample[i] <= ss[i]+delta
                    diff = sample[i] - F(aa[i], 2)
                    mean[i] += mass*diff
                    second[i] += mass*diff**2
                count += 1
                return
            order = sorted(pool, key=lambda i: (weight[i]*(1+(typ[i] == last)), i), reverse=True)
            take = min(len(pool), (trial+len(pool)+last) % 3)
            picks = order[:take]
            rem = pool-set(picks)
            anew = aa[:]
            for v in picks:
                anew[typ[v]] += weight[v]
            for draw in (picks+[None]*2)[:2]:
                sn, dn = ss[:], sample[:]
                typdraw = None if draw is None else typ[draw]
                if draw is not None:
                    dn[typdraw] += weight[draw]
                chosen = None
                if rem:
                    chosen = max(rem, key=lambda j: (typ[j] == typdraw, weight[j], j))
                    sn[typ[chosen]] += weight[chosen]
                if not picks and chosen is None:
                    raise AssertionError("stationary branch")
                path(rem-{chosen}, anew, sn, dn, mass/2, -1 if chosen is None else typ[chosen])
        path(set(range(m)), [0]*ntype, [0]*ntype, [0]*ntype, F(1), -1)
        assert mean == [0]*ntype
        assert all(v <= (m+1)*delta**2 for v in second)
    return count


def weak_banks():
    rng = Random(872012)
    cut_tests = splits = 0
    for trial in range(36):
        n = 5+trial % 4
        atom = [rng.randint(1, 8) for _ in range(n)]
        total = sum(atom)
        a = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i):
                a[i][j] = a[j][i] = F(rng.randrange(5), 4)
        eps = F(1, 50)
        parts = [list(range(n))]
        old = None
        while True:
            step = [[F(0)]*n for _ in range(n)]
            for u in parts:
                for v in parts:
                    x = sum(F(atom[i]*atom[j])*a[i][j] for i in u for j in v)
                    x /= sum(atom[i] for i in u)*sum(atom[j] for j in v)
                    for i, j in ((i, j) for i in u for j in v):
                        step[i][j] = x
            energy = sum(atom[i]*atom[j]*step[i][j]**2 for i in range(n) for j in range(n))/total**2
            if old is not None:
                assert energy-old > eps**2
            assert energy <= 1
            old = energy
            for mask in range(1 << n):
                cut_tests += 1
                d = [i for i in range(n) if mask >> i & 1]
                disc = sum(atom[i]*atom[j]*(a[i][j]-step[i][j]) for i in d for j in d)
                if abs(disc) > eps*total**2:
                    parts = [w for v in parts for w in ([i for i in v if i in d],
                                                         [i for i in v if i not in d]) if w]
                    splits += 1
                    break
            else:
                break
    return cut_tests, splits


if __name__ == "__main__":
    print("full integer boards and reachable live/turn states:", *small_boards())
    print("quotient states and deep greedy policy equalities:", *projected())
    print("actual prepared point primes and remaining pair slots:", *physical_prep())
    print("exact adaptive-sampling terminal paths:", threshold_samples())
    print("exact induced-bank comparisons and positive energy increments:", *weak_banks())
