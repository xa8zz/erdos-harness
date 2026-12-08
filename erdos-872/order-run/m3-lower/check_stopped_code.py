"""Exact small checks for the code parsing and ancestral state identities."""

from fractions import Fraction as F
from itertools import product


ROOTS = ((F(1, 3), F(1, 2)), (F(2, 5), F(1, 3)), (F(1, 32), F(1, 6)))
CUT = F(1, 1000)


def window(word):
    if not word or word[0] != 2:
        return 1 if word else 0
    residual = F(1)
    for k, label in enumerate(word[1:], 2):
        residual *= ROOTS[label][0]
        if residual <= CUT:
            return k
    return 0


def stopped():
    states = [((), F(1))]
    result = []
    while states:
        word, p = states.pop()
        if window(word):
            result.append((word, p))
        else:
            states.extend((word + (label,), p * q) for label, (_, q) in enumerate(ROOTS))
    assert sum(p for _, p in result) == 1
    code = {w for w, _ in result}
    assert not any(w[:k] in code for w in code for k in range(1, len(w)))
    counts = {}
    for w in code:
        counts[len(w)] = counts.get(len(w), 0) + 1
    return counts


def state():
    checks = 0
    for digits in product(((1, F(1, 4), F(3, 4)), (2, F(1, 5), F(7, 20)),
                           (3, F(1, 10), F(1, 5))), repeat=6):
        k = F(0)
        for r, u, t in digits:
            k = 3**r * (u / t + u * k)
        reversed_sum, prod_tail = F(0), F(1)
        for r, u, t in reversed(digits):
            reversed_sum += 3**r * (u / t) * prod_tail
            prod_tail *= 3**r * u
        assert k == reversed_sum
        s = F(1, 10000)
        assert 3 * (s / (1 - s) + s * k) <= 3 * s * (2 + k)
        checks += 1
    return checks


if __name__ == "__main__":
    print("prefix-free stopped words by ordinary length:", sorted(stopped().items()))
    print("exact ancestral-state checks:", state())
