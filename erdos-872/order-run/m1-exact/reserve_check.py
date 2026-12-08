"""Exhaust fixed small reserve/response examples; theory handles growing pools."""

from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from random import Random

from residual_realization import primes


def linears(m, k, rng):
    triples = list(combinations(range(m), k))
    rng.shuffle(triples)
    old = set()
    out = []
    for e in triples:
        pairs = list(combinations(e, 2))
        if all(t not in old for t in pairs):
            old.update(pairs)
            out.append(frozenset(e))
    return out


def check_row():
    a = primes(120)[3:23]
    m, k = len(a), 3
    f = 6
    rng = Random(872)
    h = linears(m, k, rng)
    carriers = [f * prod(a[i] for i in e) for e in h]
    individual = [f * p for p in a]
    for x, y in combinations(carriers, 2):
        g = gcd(x, y)
        assert any(z % g == 0 for z in individual)
    h = h[:len(h) // 2 * 2]
    rng.shuffle(h)
    pr = list(zip(h[::2], h[1::2]))
    masks = [(sum(1 << i for i in x), sum(1 << i for i in y)) for x, y in pr]
    best = 0
    for s in range(1 << m):
        if s.bit_count() > best and not any(a & ~s == b & ~s == 0 for a, b in masks):
            best = s.bit_count()
    print(f"linear triples={len(h)}, pairs={len(pr)}, m={m}, every {best+1}-subset contains a whole pair")


def weighted_bank():
    rng = Random(872)
    for _ in range(120):
        n = 20
        family = [rng.getrandbits(n) for j in range(30)]
        weights = [Fraction(1)] * len(family)
        lam = Fraction(1, 5)
        s = (1 << n) - 1
        for turn in range(n // 2):
            old = sum(weights)
            pool = [i for i in range(n) if s >> i & 1]
            i = max(pool, key=lambda j: sum(w for f, w in zip(family, weights) if f >> j & 1))
            for h, f in enumerate(family):
                if f >> i & 1:
                    weights[h] *= 1 - lam
            s ^= 1 << i
            j = rng.choice([i for i in range(n) if s >> i & 1])
            for h, f in enumerate(family):
                if f >> j & 1:
                    weights[h] *= 1 + lam
            s ^= 1 << j
            assert sum(weights) <= old
    print("1,200 exact-rational simultaneous reservation price pairs passed")


if __name__ == "__main__":
    check_row()
    weighted_bank()
