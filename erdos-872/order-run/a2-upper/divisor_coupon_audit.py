"""Falsify simultaneous prime/majority-subproduct budgets on exact grids."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import factorial, prod


def check():
    den = 24
    samples = 0
    maxima = {}
    for ys in [t for k in range(1, 7) for t in combinations_with_replacement(range(2, 13), k)
               if sum(t) <= den]:
        for low in range(3, 12):
            high = low + 1
            cap = (den + low - 1) // low - 1
            prime_cost = sum(low < y <= high for y in ys) * F(1, cap)
            cost = prime_cost
            candidates = 0
            for k in range(2, len(ys) + 1):
                for t in combinations(ys, k):
                    if low < sum(t) <= high and 2 * t[-1] > high and all(2 * q < low for q in t[:-1]):
                        cost += 4 * factorial(k - 1) * F(prod(t), den**k)
                        candidates += 1
            assert cost <= 1, (ys, low, cost)
            maxima[low] = max(cost, maxima.get(low, 0))
            samples += 1
    print("all labeled prime divisors (repeated log-sizes allowed), support/band budget checks:", samples)
    print("largest finite budget:", max(maxima.values()))


if __name__ == "__main__":
    check()
