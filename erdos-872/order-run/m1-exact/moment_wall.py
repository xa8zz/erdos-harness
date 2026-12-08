"""Exact rational checks for bounded-order labelled-incidence ambiguity."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm, prod


def defects(r, k):
    assert k % r == 0 and k // r >= 2
    ds = [0, 1, *(i * (k // r) for i in range(1, r + 1))]
    a = [F(1, prod(x - y for y in ds if y != x)) for x in ds]
    a = [x / a[0] for x in a]
    s = sum(x for x in a if x > 0)
    plus = {d: v / s for d, v in zip(ds, a) if v > 0}
    minus = {d: -v / s for d, v in zip(ds, a) if v < 0}
    for j in range(r + 1):
        assert sum(v * d**j for d, v in plus.items()) == sum(v * d**j for d, v in minus.items())
    assert 0 in plus and 0 not in minus
    return plus, minus


def verify_mixed(r, k):
    plus, minus = defects(r, k)
    for a in range(r + 1):
        for b in range(r + 1 - a):
            def frequency(law):
                return sum(v * comb(k - a - b, d - b) / comb(k, d)
                           for d, v in law.items() if 0 <= d - b <= k - a - b)
            assert frequency(plus) == frequency(minus)
    return plus, minus


def explicit(r, k):
    pair = verify_mixed(r, k)
    t = lcm(*[(v / comb(k, d)).denominator for law in pair for d, v in law.items()])
    answers = []
    for law in pair:
        wheel = []
        for d, p in law.items():
            for s in combinations(range(k), d):
                wheel.extend([s] * int(t * p / comb(k, d)))
        assert len(wheel) == t
        counts = Counter()
        seen = 0
        for idx in product(range(t), repeat=r + 1):
            bad = wheel[sum(idx) % t]
            seen += not bad
            labels = tuple((i, i in bad) for i in range(k)) + tuple((k + j, i) for j, i in enumerate(idx))
            for m in range(r + 1):
                counts.update(combinations(labels, m))
        answers.append((counts, seen))
    assert answers[0][0] == answers[1][0] and answers[1][1] == 0
    m = t ** (r + 1)
    return t, m, m - answers[0][1] + 1, m + 1


if __name__ == "__main__":
    for r in range(1, 8):
        for h in [3, 16, 256]:
            k = r * h
            plus, _ = verify_mixed(r, k)
            print(f"r={r} k={k} unhit={float(1-plus[0]):.8f} separation≈{float(1/(1-plus[0])):.4f}")
    for r, k in [(1, 3), (1, 8), (2, 4)]:
        print("fully enumerated r,k,period,top count,A upper,B lower:", r, k, *explicit(r, k))
