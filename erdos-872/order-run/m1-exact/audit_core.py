"""Direct disjoint-fiber minimax vs the sum of separate Hanner means."""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt

from audit_m4_starter import value
from core_freeze import Thermo
from residual_realization import divisors, primes


def main():
    tested = 0
    for n, y in [(21, 3), (33, 5), (58, 7), (79, 8)]:
        pp = [p for p in primes(n) if p * y > n and p > isqrt(n)][:5]
        th = Thermo(y, (1 << y) - 1)
        for ds in range(1 << (y - 1)):
            d = {1} | {j + 2 for j in range(y - 1) if ds >> j & 1}
            if any(divisors(x) - d for x in d):
                continue
            for sub in combinations(pp, min(3, len(pp))):
                xs = [p * x for p in sub for x in d if p * x <= n]
                l, r = value(sorted(xs), lambda _: 1)
                stats = [th.thermo(sum(1 << (x - 1) for x in d if p * x <= n)) for p in sub]
                m = sum(F(v, th.unit) for _, v in stats)
                tau = max(F(t, th.unit) for t, _ in stats)
                assert m - tau <= r <= m <= l <= m + tau and tau <= y
                tested += 1
    print(tested, "exact direct arithmetic-fiber sum checks passed")


if __name__ == "__main__":
    main()
