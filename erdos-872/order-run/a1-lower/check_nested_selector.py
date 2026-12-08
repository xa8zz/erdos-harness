"""Exact integer checks of the one-round selector. Run with Python 3."""

from itertools import combinations, product
from random import Random


def greedy(edges, captured, phi):
    available = set().union(*edges) - captured
    prefix = set()
    while available:
        h, v = max(
            (sum(w for e, w in zip(edges, phi) if prefix <= e and x in e), x)
            for x in available
        )
        if not h:
            break
        available.remove(v)
        prefix.add(v)
    return next(i for i, e in enumerate(edges) if prefix <= e)


def check(edges, captured, weights):
    r = max(map(len, edges))
    # All bank entries scaled by 2**r, so there is no rounding.
    phi = [w << (r - len(e - captured)) for e, w in zip(edges, weights)]
    f = greedy(edges, captured, phi)
    new = edges[f] - captured
    after = [p << len(e & new) for p, e in zip(phi, edges)]
    assert after[f] == weights[f] << r
    before = sum(phi)
    assert sum(after) >= before
    for v in set().union(*edges) - captured - new:
        assert sum(a for a, e in zip(after, edges) if v not in e) >= before
    for i, w in enumerate(weights):
        if i != f:
            assert sum(after) - after[i] + (w << r) >= before


def randomized(seed=872, rounds=5000):
    rand = Random(seed)
    for _ in range(rounds):
        n = rand.randrange(1, 12)
        vertices = range(n)
        edges = [
            frozenset(x for x in vertices if rand.randrange(2))
            for _ in range(rand.randrange(1, 31))
        ]
        check(
            edges,
            {x for x in vertices if rand.randrange(2)},
            [rand.randrange(1, 100) for _ in edges],
        )
    return rounds


def exhaustive():
    vertices = range(3)
    subsets = [frozenset(i for i in vertices if mask >> i & 1) for mask in range(8)]
    count = 0
    for ws in product(range(3), repeat=7):
        edges = [e for e, w in zip(subsets[1:], ws) if w]
        if not edges:
            continue
        weights = [w for w in ws if w]
        for c in subsets:
            check(edges, c, weights)
            count += 1
    return count


def rosero():
    # The six edges of K4, with a fifth, common, fiber slot.
    full = [frozenset((0, a, b)) for a, b in combinations(range(1, 5), 2)]
    count = 0
    for mask in range(1, 1 << len(full)):
        edges = [e for i, e in enumerate(full) if mask >> i & 1]
        for c in range(32):
            check(edges, {i for i in range(5) if c >> i & 1}, [1] * len(edges))
            count += 1
    return count


if __name__ == "__main__":
    print("exhaustive weighted incidence states:", exhaustive())
    print("Rosero fiber states:", rosero())
    print("random weighted incidence states:", randomized())
