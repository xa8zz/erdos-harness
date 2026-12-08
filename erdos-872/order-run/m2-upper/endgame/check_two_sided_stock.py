from fractions import Fraction as F
from itertools import product
from math import prod


def head(*costs):
    xs = tuple(map(F, costs))
    u = 1 - sum(xs)
    assert all(1 - sum(xs[:j]) >= xs[j - 1] for j in range(1, len(xs)))
    assert 0 < u < xs[-1]
    return xs, u, 3 ** len(xs) * u


letters = (
    (head("81/200", "3/8"), head("97/100")),
    (head("49/50"), head("17/50", "3/10", "27/100"), head("24/25")),
)
theta = max(prod(h[2] for h in w) for w in letters)
partial = max(
    prod(h[2] for h in w[i:j])
    for w in letters for i in range(len(w) + 1) for j in range(i, len(w) + 1)
)
size = max(3 ** len(h[0]) for w in letters for h in w)
cap = 4 * max(map(len, letters)) * size * partial ** 2 / (1 - theta)
assert theta < 1 < partial


def histories():
    checks = 0
    for word in product(letters, repeat=6):
        hs = [(i, *h) for i, w in enumerate(word) for h in w]
        for cut in range(1, len(hs)):
            left, right = hs[:cut], hs[cut:]
            for depth in range(4):
                backward = sum(
                    J / xs[-1] * prod(z[3] for z in left[j + 1:])
                    for j, (i, xs, _, J) in enumerate(left)
                    if left[-1][0] - i - 1 >= depth
                )
                forward = sum(
                    sum(3 ** k * x for k, x in enumerate(xs))
                    * prod(z[3] for z in right[:j])
                    for j, (i, xs, _, _) in enumerate(right)
                    if i - right[0][0] - 1 >= depth
                )
                assert max(backward, forward) <= cap * theta ** depth
                checks += 1
    return checks


if __name__ == "__main__":
    print(histories(), "exact two-sided finite-letter tail comparisons passed")
