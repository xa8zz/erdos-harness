"""Integer-only independent full-round falsifier for the bounded-slot selector."""

from itertools import combinations
from random import Random


def check(edges, captured, values, rank):
    vertices = set().union(*edges) - captured
    if not vertices:
        return 0
    s = rank + 2
    # Multiplication by s**rank clears every denominator.
    weights = {e: s ** len(e & captured) * values[e] for e in edges}
    star = lambda x: sum(weights[e] for e in edges if x in e)
    v = max(vertices, key=star)
    a = [e for e in edges if v in e]
    h = star(v)
    heavy = {x for x in vertices if (rank+1) * sum(weights[e] for e in a if x in e) > rank*h}
    candidates = [f for f in a if heavy <= f]
    assert candidates
    for f in candidates:
        score = s**rank * values[f]
        post = {e: s**len(e & (captured | f)) * values[e] for e in edges if e != f}
        for x in vertices - f:
            assert score + sum(c for e, c in post.items() if x not in e) >= sum(weights.values())
        for g in post:
            assert score + s**rank * values[g] + sum(post.values()) - post[g] >= sum(weights.values())
    return 1


def main():
    q = Random(8724)
    checks = 0
    for n, rank, trials in [(4, 2, 4000), (5, 3, 10000), (6, 4, 10000), (8, 5, 8000)]:
        edges = tuple(map(frozenset, combinations(range(n), rank)))
        for _ in range(trials):
            e = [edge for edge in edges if q.randrange(4)]
            c = {x for x in range(n) if q.randrange(2)}
            if not e or len(c) == n:
                continue
            checks += check(e, c, {edge: q.randrange(1, 7) for edge in e}, rank)
    print(f"{checks} seeded nontrivial states; all ties, all star and exact replies passed")


if __name__ == "__main__":
    main()
