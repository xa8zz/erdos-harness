"""Exact renewal-integral lower witness and variable-weight integer replays."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, prod
from random import Random

from check_rankfree import Board


def last_true(n, pred):
    lo, hi = 0, n + 1
    assert pred(lo)
    while lo + 1 < hi:
        m = (lo + hi)//2
        if pred(m):
            lo = m
        else:
            hi = m
    return lo


def integral_certificate():
    # u=t^(11/40); integrand v(t)*(v(t)/(1+t))^(11/40) decreases in u.
    m, scale = 1024, 10**5
    jmax = last_true(m, lambda j: 2**11*j**40 <= m**40)
    total = 0
    for j in range(2, jmax+1):
        z = 1 + last_true(scale, lambda z: z**11*m**40 < j**40*scale**11)
        assert (z-1)**11*m**40 < j**40*scale**11 <= z**11*m**40
        a, c = 8*scale-11*z, 16*(scale+z)
        w = last_true(scale, lambda w: w**40*c**11 <= scale**40*a**11)
        total += a*w
    bound = Q(40*total, 11*m*16*scale**2)
    assert jmax == 846 and bound == Q(564061760189, 563200000000) > 1
    return jmax, bound


def mixed_certificate():
    m, scale = 4096, 10**5
    jmax = last_true(m, lambda j: j**10*50**3 <= m**10*49**3)
    total = 0
    for j in range(2, jmax+1):
        z = 1 + last_true(scale, lambda z: z**3*m**10 < j**10*scale**3)
        assert (z-1)**3*m**10 < j**10*scale**3 <= z**3*m**10
        a, c = 7*scale-6*z, 14*(scale+z)
        w = last_true(scale, lambda w: w**10*c**3 <= scale**10*a**3)
        total += a*w
    bound = Q(10*total, 3*m*14*scale**2)
    assert jmax == 4071 and bound == Q(21541564653019, 21504000000000) > 1
    for cap in range(3, 10000):
        dy = 1 << (cap.bit_length()-1)
        tri = 3 << ((cap//3).bit_length()-1)
        assert (cap+1)*(Q(4, 7*dy)+Q(3, 7*tri)) <= Q(12, 7)
    return jmax, bound


def many_phase_certificate():
    B, S = 4096, 10**5
    jmax = last_true(B, lambda j: j**13*50**4 <= B**13*49**4)
    total = 0
    for j in range(2, jmax+1):
        z = 1 + last_true(S, lambda z: z**4*B**13 < j**13*S**4)
        assert (z-1)**4*B**13 < j**13*S**4 <= z**4*B**13
        A, D = 40*S-29*z, 80*(S+z)
        w = last_true(S, lambda w: w**13*D**4 <= S**13*A**4)
        total += A*w
    bound = Q(13*total, 4*B*80*S**2)
    assert jmax == 4070 and bound == Q(13120901865992427, 13107200000000000) > 1
    M = 128
    phase = 1/sum(Q(1, k) for k in range(M+1, 2*M+1))
    assert phase < Q(29, 20)
    for j in range(M, 2*M):
        for u in (Q(j), Q(j)+Q(3, 4)):
            ratio = sum(phase*u/(m*(m+1))*(1 if m <= u else 2) for m in range(M, 2*M))
            assert ratio == phase*u/(j+1) <= phase
    for m in range(3, 55):
        blocks = [m]
        for d in range(m.bit_length()-1):
            Bavg = Q(m, 2**d)
            assert len(blocks) == 2**d and max(blocks)-min(blocks) <= 1
            assert Q(len(blocks), sum(blocks)) == 1/Bavg
            blocks = [a for x in blocks for a in (x//2, x-x//2)]
    return jmax, bound, phase


def debt_identities(K=Q(11, 4), upper=Q(1, 2)):
    nodes = 0
    for choices in product((upper, Q(1, 3), Q(1, 7), Q(1, 15)), repeat=5):
        s, w, z = [Q(1)], [Q(1), Q(1, 2)], Q(2)
        for t in choices:
            prev, sold = z, s[-1]
            s.append(z*sold/t)
            v = Q(1, 2)-K*t/4
            assert w[-1]*v == w[-1]/2-K/4*sum(a*b for a,b in zip(w, s[:-1]))/s[-1]
            w.append(w[-1]*v)
            z = (1+t)/v
            assert z == sum(a*b for a,b in zip(w, s))/(s[-1]*w[-1])
            assert s[-1]*z/(sold*prev) == (1+t)/(t*v)
            assert 2 <= z <= (1+upper)/(Q(1,2)-K*upper/4) and s[-1] >= 2*sold/upper
            nodes += 1
    return nodes


def entropy_hierarchies():
    rng = Random(872)
    for n in range(2, 70):
        nodes = []
        def split(size):
            if size > 1:
                cuts = sorted(rng.sample(range(1, size), rng.randrange(1, min(size, 5))))
                children = [v-u for u,v in zip([0]+cuts, cuts+[size])]
                nodes.append((size, len(children)))
                for m in children:
                    split(m)
        split(n)
        area = sum(1+sum(d-1 for s,d in nodes if s > c) for c in range(1, n))
        assert area == sum(s*(d-1) for s,d in nodes)
        assert 2**area >= n**n
    return 68


def arithmetic_replays(mixed=False, balanced=False):
    from sympy import nextprime
    def primes(start, n):
        answer = []
        for _ in range(n):
            start = int(nextprime(start))
            answer.append(start)
        return tuple(answer)
    small = ([primes(s, 12 if balanced else 7) for s in (1000, 2**22, 2**51)] if mixed or balanced
             else [primes(s, 2) for s in (10, 2**16, 2**80)])
    n = 2**820
    last = {(i,j): primes(4*n//(5*small[i][0]*small[j][0]), 2 if mixed or balanced else 4)
            for i, j in combinations(range(len(small)), 2)}
    bins = sorted(small + [(q,) for qs in last.values() for q in qs], key=lambda ps: ps[0])
    targets, weights = [], {}
    for (i, j), qs in last.items():
        sold, snew = log(small[i][0]), log(small[j][0])
        t = 2*sold/snew
        K = 29/20 if balanced else 12/7 if mixed else 11/4
        v = .5 - K*t/4
        z = (1+t)/v
        assert 0 < t <= (.98 if mixed or balanced else .5) and 2 <= z <= (24.75 if mixed or balanced else 9.6)
        for target in product(small[i], small[j], qs):
            if n//2 < prod(target) <= n:
                targets.append(target)
                w = .5*v
                root = .5 - K*z*snew/(4*log(target[-1]))
                assert root > 0
                weights[target] = (1, .5, w, root*w)
    assert len({ws[2] for ws in weights.values()}) >= 3
    stats = Counter()
    for i in range(6 if balanced else 18):
        board = Board(n, bins, targets, seed=19+i, first=(None, 2, 6)[i%3],
                      mode=("passes", "mixed", "greedy", "quiet")[i%4],
                      weights=weights, headroom=.73, mixed_blocks=mixed, balanced_packets=balanced)
        stats.update(board.run())
    assert stats["ambiguous_cells"] and stats["fat_claims"] and stats["routed"] and stats["exact"]
    if mixed:
        assert stats["triadic_sector"] and stats["dyadic_sector"]
    if balanced:
        assert all(stats[f"balanced_packet_{i}"] for i in range(3))
    return len(targets), dict(sorted(stats.items()))


if __name__ == "__main__":
    j, q = integral_certificate()
    print(f"single-grid right endpoints 2..{j}: integral ≥ {q} = {float(q):.12f} > 1")
    j, q = mixed_certificate()
    print(f"mixed-grid right endpoints 2..{j}: integral ≥ {q} = {float(q):.12f} > 1")
    j, q, phase = many_phase_certificate()
    print(f"128-phase K={float(phase):.12f}; endpoints 2..{j}: integral ≥ {q} = {float(q):.12f} > 1")
    print(f"exact prefix-debt and time-change identities: {debt_identities()+debt_identities(Q(29,20), Q(49,50))} transitions")
    print(f"nested hierarchy entropy/area identities: {entropy_hierarchies()} exact trees")
    size, stats = arithmetic_replays()
    print(f"18 variable-weight real-divisibility schedules, {size} targets: {stats}")
    size, stats = arithmetic_replays(True)
    print(f"18 mixed-block real-divisibility schedules, {size} targets: {stats}")
    size, stats = arithmetic_replays(balanced=True)
    print(f"6 balanced-packet real-divisibility schedules, {size} targets: {stats}")
