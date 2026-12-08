"""Exact small-product gap law and discounted drafting coefficients."""

from fractions import Fraction as Q
from itertools import product
from math import exp, factorial, log


lam, B = Q(23, 50), 18
c = 1 / (2 * (B * lam - 1))
assert (1 - c) / 2 > lam
for h in range(1, 200):
    charge = sum(Q(2 ** (d - 1), (2 * B)**d) * lam ** (h - d - 1) for d in range(1, h))
    assert (lam ** (h - 1) - charge) / 2 >= lam**h

for m in (4, 5, 6):
    p = Q(sum(a-b >= m-1 for a, b in product(range(m), repeat=2)), m**2)
    prev = cur = Q(1)
    for j in range(2, 7):
        prev, cur = cur, cur - p * prev
        actual = Q(sum(all(x[t]-x[t+1] < m-1 for t in range(j-1)) for x in product(range(m), repeat=j)), m**j)
        assert cur == actual

S = 1.05
p = log(B / S)**2 / 128
beta = 0.995 * log(float(lam) * 7.99 * 0.93) / (8 + log(S))
assert 1 / (S * (1 - 1/(S * exp(8)))) < 0.97
assert p < 0.065 < 0.93 * 0.07 and beta > 0.15


def exp_low(x, n):
    return sum(x**j / factorial(j) for j in range(n + 1))


def exp_high(x, n):
    return exp_low(x, n) + x**(n + 1) / factorial(n + 1) / (1 - x/(n + 2))


assert exp_low(Q(57, 20), 18) > Q(120, 7)
assert Q(57, 20)**2 / 128 < Q(65, 1000) < Q(93, 100) * Q(7, 100)
assert exp_high(Q(61, 50), 12) < lam * Q(799, 100) * Q(93, 100)
assert Q(995, 1000)*Q(61, 50) > Q(3, 20)*(8 + Q(1, 20))
print(f"surcharge={c}, adjacent failure={p:.10f}, beta={beta:.10f}; all checks passed")
