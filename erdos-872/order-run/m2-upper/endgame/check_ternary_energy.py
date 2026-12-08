"""Directed checks of the dominant integer marginal-copy breakpoint."""

from fractions import Fraction as F


Q = 10 ** 18
COST = (4, 15, 37)
MULT = (1, 3, 7)


def ceil(a, b):
    return (a + b - 1) // b


def root(n, k, den):
    lo, hi = Q, 2 * Q
    target = Q ** n * k
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m ** n * den <= target:
            lo = m
        else:
            hi = m
    return lo, lo + (lo ** n * den != target)


def mul(x, y, upper):
    return ceil(x * y, Q) if upper else x * y // Q


def power(x, n, upper):
    y = Q
    while n:
        if n % 2:
            y = mul(y, x, upper)
        n //= 2
        if n:
            x = mul(x, x, upper)
    return y


def odds(x, c, upper):
    y = power(x, c, upper)
    k = max(1, ceil(Q, y - Q))
    v = power(y, k, upper)
    return ceil(v, k) if upper else v // k


def value(x, y, upper):
    out = Q
    for c, n in zip(COST, MULT):
        out = mul(out, power(Q + odds(x, c, upper), n, upper), upper)
    denom = power(y, 308, not upper)
    return ceil(out * Q, denom) if upper else out * Q // denom


def check():
    lo, hi = root(37, 2, 1)
    best = value(lo, hi, False)
    second = comparisons = 0
    for c in COST:
        for k in range(1, 301):
            if (c, k) == (37, 1):
                continue
            x, y = root(c, k + 1, k)
            if y * 1000 <= 1001 * Q:
                continue
            second = max(second, value(y, x, True))
            comparisons += 1
    assert 100 * best > 101 * second
    low, high = F(lo, Q), F(hi, Q)
    assert F(14, 13) < low ** 4 <= high ** 4 < F(13, 12)
    assert F(5, 4) < low ** 15 <= high ** 15 < F(4, 3)
    loss = max(min((high ** 4 * F(13, 14)) ** a * (F(4, 3) / low ** 15) ** b
                   for a in range(37) for b in range(3) if (4 * a - 15 * b) % 37 == d)
               for d in range(37))
    assert loss < F(102, 100)
    p = [F(odds(lo, c, False), Q + odds(lo, c, False)) for c in COST]
    assert sum(n * x for n, x in zip(MULT, p)) / 11 > F(55, 100)
    assert sum(c * n * x for c, n, x in zip(COST, MULT, p)) / 11 > F(175, 10)
    print(comparisons, "nonleading breakpoints; exp(11φ) lower / runner-up upper:", best, second, "over", Q)
    print("37 slack residues, common rounding upper:", ceil(loss.numerator * Q, loss.denominator), "over", Q)


if __name__ == "__main__":
    check()
