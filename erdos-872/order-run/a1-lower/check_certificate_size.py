"""Check integer rank optima and the finite fractional masking ceiling."""

from math import isqrt, lgamma, log
from random import Random


def size_check():
    for log_h in (10, 100, 1000, 10000):
        def base(k):
            return (k - 1) * log_h - lgamma(k)

        def a4_loss(k):
            return (2**k - 2) * log(2**k - 1)

        ranks = range(1, 24)
        b2 = max(ranks, key=lambda k: base(k) - 2**k * log(2))
        old = max(ranks, key=lambda k: base(k) - a4_loss(k))
        print(f"log H = {log_h}: base-two and A4 maximizing ranks {b2}, {old}")


def mask_check(seed=872):
    r = Random(seed)
    for n in range(3, 301):
        targets = range(n // 2 + 1, n + 1)
        ds = {t: {d for d in range(2, t) if t % d == 0} for t in targets}
        w = {t: r.randrange(8) / 8 for t in targets}
        g = {t: {d for d in ds[t] if r.randrange(2)} for t in targets}
        b = max(
            sum(w[t] for t in targets if d in ds[t] - g[t])
            for d in range(2, n + 1)
        )
        value = sum(w[t] * 2 ** -len(g[t]) for t in targets) / (b + 1)
        assert value <= isqrt(n) + sum(2 ** (-len(ds[t]) / 2) for t in targets)
    print("298 finite masking checks passed")


if __name__ == "__main__":
    size_check()
    mask_check()
