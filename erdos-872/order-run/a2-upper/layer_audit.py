"""Finite checks for nested boundaries and biased, bandwise group sweeps."""

from functools import cache
from itertools import combinations

from cones import least_factors, partition


@cache
def roots(n):
    return partition(n, least_factors(n))[0]


@cache
def layer(n, depth):
    if depth == 0:
        return ((1, n),)
    return tuple((r * v, q) for r in roots(n) for v, q in layer(n // r, depth - 1))


def check_layers():
    tests = 0
    for n in [*range(2, 100), 1000, 10000, 100000]:
        for d in range(1, 5):
            mask = bytearray(n + 1)
            for v, q in layer(n, d):
                assert q == n // v
                for x in range(v, n + 1, v):
                    assert not mask[x]
                    mask[x] = 1
            assert sum(mask) == sum(q for _, q in layer(n, d))
            tests += 1
    print("disjoint hierarchy and rounding checks:", tests)


def biased_draft():
    cases = 0
    for weights in [(1, 3, 2), (7, 3, 4, 9), (2, 5, 3, 5, 6), (9, 8, 3, 11, 1, 4)]:
        total = sum(weights)
        n = len(weights)
        for cap in range(1, 5):
            @cache
            def worst(rem):
                if not rem:
                    return 0
                cleared = max(rem, key=lambda j: weights[j])
                after = tuple(j for j in rem if j != cleared)
                return max(sum(weights[j] for j in taken) +
                           worst(tuple(j for j in after if j not in taken))
                           for k in range(min(cap, len(after)) + 1)
                           for taken in combinations(after, k))

            for pre in range(1 << n):
                paid = sum(w for j, w in enumerate(weights) if pre >> j & 1)
                rem = tuple(j for j in range(n) if not pre >> j & 1)
                survived = paid + worst(rem)
                assert survived * (cap + 1) <= cap * total + paid
                cases += 1
    print("all opposing group preemptions incl. passes and all prehit sets:", cases)


def large_prime_bijection():
    tested = 0
    for n in range(3, 601):
        lf = least_factors(n)
        found = set()
        for r in roots(n):
            k, p, y = 0, 1, r
            while y > 1:
                p = lf[y]
                y //= p
                k += 1
            if k >= 3 and p**3 > n:
                found.add(r)
        predicted = {p * t for p in range(2, n + 1) if lf[p] == p and p*p <= n < p**3
                     for t in roots(n // p) if lf[t] != t}
        assert found == predicted, (n, found ^ predicted)
        tested += 1
    print("largest-prime composite-child bijection boards:", tested)


if __name__ == "__main__":
    check_layers()
    biased_draft()
    large_prime_bijection()
