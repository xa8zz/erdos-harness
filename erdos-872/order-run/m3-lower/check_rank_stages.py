from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, prod


def caps():
    counts = 0
    weights = tuple(F(1, p) for p in (17, 19, 23, 29, 31, 37, 41))
    w = sum(weights)
    for r in range(2, 6):
        cards = list(combinations(range(len(weights)), r))
        prices = [prod(weights[i] for i in c) for c in cards]
        for j in range(1, r + 1):
            ranks = [frozenset(v) for v in combinations(range(len(weights)), j)]
            for i in ranks:
                z = sum(v for c, v in zip(cards, prices) if i.issubset(c))
                assert z <= max(weights)**j * w**(r-j) / factorial(r-j)
                counts += 1
            if j == r:
                continue
            for i, k in combinations(ranks, 2):
                both = i | k
                z = sum(v for c, v in zip(cards, prices) if both.issubset(c))
                assert z <= max(weights)**(j + 1) * w**(r-j-1) / factorial(r-j-1)
                counts += 1
    return counts


def ratios(r):
    point = F(r, r + 1) ** r
    lower = point * prod(F(1, 2**comb(r, j)) for j in range(2, r))
    upper = point * prod(F(comb(r, j), 1 + comb(r, j)) for j in range(2, r))
    return lower, upper


if __name__ == "__main__":
    print("original face and pair-codegree bounds", caps())
    assert ratios(2) == (F(4, 9), F(4, 9))
    assert ratios(3) == (F(27, 512), F(81, 256))
    for r in (2, 3, 4):
        print("empty/prepared harmonic range", r, *(str(x) for x in ratios(r)))
