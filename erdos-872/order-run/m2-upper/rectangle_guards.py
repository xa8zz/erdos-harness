"""Exact finite checks for the conditional pair-guard rectangle lemma."""

from fractions import Fraction
from itertools import product
import random


def rectangles(n):
    grid = []
    for rows in range(1, 1 << n):
        for cols in range(1, 1 << n):
            grid.append(sum(cols << (n * i) for i in range(n) if rows >> i & 1))
    return grid


def cover(n, holes):
    degrees = [(holes >> (n * i) & ((1 << n) - 1)).bit_count() for i in range(n)]
    return min(
        sum(a > d for a in degrees) + (Fraction((d + 1) ** (d + 1), d**d) if d else 1)
        for d in range(n + 1)
    )


def weighted(mask, weights):
    return sum(w for i, w in enumerate(weights) if mask >> i & 1)


def check(n, holes, weights, grid):
    legal = [box for box in grid if not (box & holes)]
    best = max((weighted(box, weights) for box in legal), default=0)
    total = weighted(~holes, weights)
    assert best * cover(n, holes) >= total, (n, holes, weights)


def adversarial_tables(n):
    from functools import cache

    full = (1 << (n * n)) - 1
    grid = rectangles(n)

    @cache
    def turns(holes, owned):
        live = full ^ (holes | owned)
        if not live:
            return 0
        choices = [box & live for box in grid if not (box & holes)]
        best = max(a.bit_count() for a in choices)
        outcomes = []
        for claim in set(a for a in choices if a.bit_count() == best):
            rem = live ^ claim
            if not rem:
                outcomes.append(1)
                continue
            # An adversary may project a higher guard to an owned cell.
            worsened = []
            for i in range(n * n):
                bit = 1 << i
                if not (holes & bit):
                    worsened.append(turns(holes | bit, (owned | claim) & ~bit))
            outcomes.append(1 + max(worsened))
        return min(outcomes)

    return {e: max(turns(h, 0) for h in range(full + 1) if h.bit_count() == e)
            for e in range(n * n + 1)}


def main():
    rng = random.Random(35597)
    cases = 0
    for n in (2, 3):
        grid = rectangles(n)
        for holes in range(1 << (n * n)):
            for weights in ([1] * (n * n), list(range(1, 1 + n * n)), [rng.randrange(10) for _ in range(n * n)]):
                check(n, holes, weights, grid)
                cases += 1
    for n in (4, 5):
        grid = rectangles(n)
        for density, _ in product((0.05, 0.3, 0.5, 0.8), range(45)):
            holes = sum((rng.random() < density) << i for i in range(n * n))
            weights = [rng.randrange(31) for _ in range(n * n)]
            check(n, holes, weights, grid)
            cases += 1
    turns = {n: adversarial_tables(n) for n in (2, 3)}
    print("weighted cover inequalities:", cases, "worst turns by initial hole count:", turns)


if __name__ == "__main__":
    main()
