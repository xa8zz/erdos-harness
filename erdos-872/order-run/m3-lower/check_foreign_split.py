"""Check a nearly-majority filler split: rank goes up without vanishing weight."""

from fractions import Fraction as F
from itertools import combinations


def cap(xs, budget):
    if len(xs) == 1:
        return budget // xs[0]
    x, rest = xs[0], xs[1:]
    return max(k * cap(rest, budget - k * x)
               for k in range(1, 1 + (budget - sum(rest)) // x))


def survival(xs):
    out = F(1)
    for k in range(1, len(xs) + 1):
        for ss in combinations(xs, k):
            b = cap(sorted(ss, reverse=True), F(1))
            out *= F(b, b + 1)
    return out


def heads(xs):
    budget, acc, total, out = F(1), [], F(0), []
    for x in sorted(xs, reverse=True):
        acc.append(x)
        total += x
        if total + x > budget:
            out.append(tuple(acc))
            budget -= total
            acc, total = [], F(0)
    return tuple(out)


if __name__ == "__main__":
    for den in (100, 1000, 10000, 100000):
        sigma = F(1, den)
        t, u, e = F(1, 2) - sigma, sigma / 16, 5 * sigma / 2
        E = tuple(t / 4 + i * sigma ** 2 / 100 for i in (-3, -1, 1, 3))
        d = 1 - t - u
        g = d - e
        assert tuple(map(len, heads((d, *E)))) == (1, 4)
        assert tuple(map(len, heads((g, e, *E)))) == (5, 1)
        ratio = survival((g, e, *E)) / survival((d, *E))
        assert sum(E) == t and g + e == d
        print(den, f"{float(ratio):.9f}", "foreign/marked full ideal survival")
