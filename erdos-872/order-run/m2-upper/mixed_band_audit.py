"""Exact integer checks of the mixed root/exterior routing and coupon budgets."""

from collections import Counter
from fractions import Fraction as F
from math import factorial, gcd

from interdiction_replay import Board


def check(n):
    b = Board(n)
    out = Counter()
    for x in range(2, n+1):
        r = b.owner[x]
        if not r:
            continue
        for d in b.divisors(x):
            if d < 2 or b.owner[d]:
                continue
            assert d < r
            out["root/external/common-multiple triples"] += 1
            if r**2 >= n*d:
                continue
            g = gcd(r, d)
            missing, z = r//g, d//g
            assert missing > 1 and b.spf[missing] == missing
            assert n*d**2 < d*z*r**2 and d*z*r <= n*d
            if d**2 > n:
                out["above-sqrt resonance witnesses"] += 1
    return out


def budgets(scale=18):
    count = 0
    def visit(weights, remaining, least):
        nonlocal count
        if weights:
            weight = Counter()
            for mask in range(1, 1 << len(weights)):
                ix = [v for i, v in enumerate(weights) if (mask >> i) & 1]
                numerator = factorial(len(ix))
                for v in ix:
                    numerator *= v
                weight[sum(ix)] += F(numerator, scale**len(ix))
            assert all(value <= 1 for value in weight.values())
            count += 1
        for v in range(least, remaining+1):
            visit([*weights, v], remaining-v, v)
    visit([], scale, 2)
    return count


if __name__ == "__main__":
    hits = Counter()
    for n in [*range(2, 501), 1000, 5000, 10000, 50000]:
        hits.update(check(n))
    print(dict(hits))
    print(f"{budgets()} donor profiles passed arbitrary-support unit budgets")
