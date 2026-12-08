"""Exact first-crossing geometry, signed directions, and arbitrary-rank prices."""

from fractions import Fraction as F
from itertools import product
from random import Random


def sample(r, rng):
    rem, last = F(1), F(0)
    asc = []
    for i in range(r):
        t = F(rng.randrange(105, 301), 100) if not i else (
            last / rem + (1 - last / rem) * F(rng.randrange(1, 19), 20))
        last = rem * t
        asc.append(last)
        rem += last
    return tuple(x / rem for x in reversed(asc)), 1 / rem


def decode(atoms):
    used = []
    for x in sorted(atoms, reverse=True):
        used.append(x)
        if sum(used) + x > 1:
            return tuple(used)
    return ()


def check():
    rng = Random(872)
    masks = slopes = atoms = 0
    for r in range(1, 9):
        for _ in range(5):
            a, u = sample(r, rng)
            assert decode(a) == a and min(a) >= F(1, 2 ** r) and min(a) > u
            direct = sum(2 ** (1 + sum(b > x for b in a)) * x for x in a)
            assert direct == sum(2 ** (1 + j) * x for j, x in enumerate(a))
            atoms += len(a)
            for mask in range((1 << r) - 1):
                s = [x for j, x in enumerate(a) if mask >> j & 1] + [u * F(2, 5), u * F(3, 5)]
                assert not decode(s) and sum(s) <= 1 - min(a) < 1 - u
                masks += 1
            for sigma in product((-1, 0, 1), repeat=r):
                if len(set(sigma)) == 1:
                    continue
                j = next(j for j, z in enumerate(sigma) if z != sigma[-1])
                delta = F(1, 10**9)
                pert = list(a)
                pert[j] += delta
                pert[-1] -= delta
                assert sum(x * s for x, s in zip(pert, sigma)) - sum(x * s for x, s in zip(a, sigma)) == delta * (sigma[j] - sigma[-1])
                slopes += 1
    print(atoms, masks, slopes, "individual prices, proper-prefix exclusions, nonconstant signed directions")


if __name__ == "__main__":
    check()
