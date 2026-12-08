"""Finite radical retraction and moments, including rooted games."""

from math import isqrt, log, prod
from random import Random

from audit_m4_starter import value


def largest(n):
    rad = [1] * (n + 1)
    for p in range(2, n + 1):
        if rad[p] == 1:
            for x in range(p, n + 1, p):
                rad[x] *= p
    return rad


if __name__ == "__main__":
    rng = Random(87203)
    cases = 0
    for n in range(2, 24):
        rad = largest(n)
        for low in [1, 2]:
            xs = list(range(low, n + 1))
            ss = [x for x in xs if x == rad[x]]
            for _ in range(3):
                w = {x: rng.randrange(11) for x in ss}
                assert value(xs, lambda x: w.get(x, 0)) == value(ss, w.get)
                cases += 2
    print("weighted radical comparisons", cases)
    for n in [1000, 100000]:
        rad = largest(n)
        for theta in [.25, .75]:
            local = []
            for p in range(2, n + 1):
                if rad[p] != p or any(p % j == 0 for j in range(2, isqrt(p) + 1)):
                    continue
                local.append(1 + (p**theta - 1) / (p * p * (1 - p ** (theta - 1))))
            moment = sum((x // rad[x]) ** theta for x in range(1, n + 1)) / n
            assert moment <= prod(local) + 1e-9
        b = log(n) ** 2
        large = sum(x // rad[x] > b for x in range(1, n + 1))
        print("n", n, "large fibers", large)
