"""Independent arithmetic checks for M4's 56a79a9."""

from functools import lru_cache
from math import log
from random import Random

from core_freeze import Thermo, bits
from residual_realization import divisors, primes


def value(xs, w):
    n = len(xs)
    dn = [sum(1 << j for j, y in enumerate(xs) if x % y == 0) for x in xs]
    up = [sum(1 << j for j, y in enumerate(xs) if y % x == 0) for x in xs]

    @lru_cache(None)
    def go(s):
        if not s:
            return 0, 0
        a, b = [], []
        for i in bits(s):
            if (s & up[i]).bit_count() == 1:
                a.append(sum(w(xs[j]) for j in bits(s & dn[i])) + go(s & ~dn[i])[1])
            if (s & dn[i]).bit_count() == 1:
                b.append(go(s & ~up[i])[0])
        return max(a), min(b)
    return go((1 << n) - 1)


if __name__ == "__main__":
    rng = Random(8721)
    count = 0
    for n in range(2, 25):
        xs = list(range(2, n + 1))
        os = xs[1::2]
        u = lambda _: 1
        full = value(xs, u)
        assert full[1] == value(os, u)[0]
        if n <= 17:
            th = Thermo(n, (1 << n) - 1)
            sig, mean = th.thermo((1 << n) - 1)
            assert sig == mean and mean <= (full[0] + 1) * th.unit <= 2 * mean
        for _ in range(4):
            ww = {x: rng.randrange(23) for x in os}
            assert value(xs, lambda x: ww.get(x, 0)) == value(os, ww.get)
            count += 2
    ims = 0
    for n in [25, 53, 129, 241, 503]:
        ps = primes(n)
        for p in ps:
            for q in ps:
                if p >= q:
                    continue
                src = [x for x in range(2, n + 1) if x % p]
                im = set()
                for x in src:
                    s = x
                    while s % q == 0:
                        s = s // q * p
                    im.add(s)
                assert len(im) == len(src) and all(x % q and divisors(x) - {1} <= im for x in im)
                ims += 1
    for n in [1103, 14011, 132463, 1786931]:
        k = int(n / log(n) ** 3)
        count_low = sum((n // u).bit_length() for u in range(1, k + 1, 2))
        assert count_low <= k * (1 + (log(n / k) + 1) / log(2))
    print("weighted shadow", count, "comparisons; all prime-pair downsets", ims,
          "cases; exact rooted means through 17; dyadic sums through 1786931")
