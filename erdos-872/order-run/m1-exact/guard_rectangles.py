"""Exact fractional rectangle cover of the complement of sparse point guards."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def powerset(n):
    return [frozenset(i for i in range(n) if j >> i & 1) for j in range(1 << n)]


def fractional(dims, red):
    r, e = len(dims), len(red)
    allsets = tuple(frozenset(range(n)) for n in dims)
    if not red:
        return [(allsets, F(1))]
    if r == 1:
        return [((allsets[0] - {a for a, in red},), F(1))]
    cert = []
    for s in range(1, r):
        for fixed in combinations(range(r), s):
            free = tuple(i for i in range(r) if i not in fixed)
            slices = {}
            for cell in red:
                key = tuple(cell[i] for i in fixed)
                slices.setdefault(key, set()).add(tuple(cell[i] for i in free))
            for key, link in slices.items():
                if len(link) ** r <= e ** (r - s):
                    continue
                for rec, w in fractional(tuple(dims[i] for i in free), link):
                    rect = [frozenset() for _ in dims]
                    for i, x in zip(fixed, key):
                        rect[i] = frozenset([x])
                    for i, x in zip(free, rec):
                        rect[i] = x
                    cert.append((tuple(rect), w))
    root = next(k for k in range(1, e + 1) if k**r >= e)
    p = F(1, 4*r*root)
    for xs in product(*(powerset(n) for n in dims[:-1])):
        bad = {y[-1] for y in red if all(y[i] in xs[i] for i in range(r-1))}
        rec = tuple(xs) + (allsets[-1] - bad,)
        if all(rec):
            hit = sum(map(len, xs))
            prob = p**hit * (1-p)**(sum(dims[:-1])-hit)
            cert.append((rec, 2 * prob / p**(r-1)))
    return cert


if __name__ == "__main__":
    rng = Random(872)
    nc, cells = 0, 0
    for dims in [(3, 4), (3, 3, 3), (2, 2, 2, 3)]:
        board = list(product(*(range(n) for n in dims)))
        for _ in range(30):
            red = set(rng.sample(board, rng.randrange(1, len(board))))
            cert = fractional(dims, red)
            cov = Counter()
            for box, wt in cert:
                for cell in product(*box):
                    assert cell not in red
                    cov[cell] += wt
            assert all(cov[x] >= 1 for x in board if x not in red)
            cells += len(board)
            nc += 1
    print(nc, "exact sparse forbidden-point certificates;", cells, "grid cells checked")
