from functools import lru_cache
from itertools import combinations
from math import prod


def plane(q):
    return [
        [frozenset(q * x + y for x in range(q) for y in range(q)
                   if (x, y, (x + y) % q)[i] == a) for a in range(q)]
        for i in range(3)
    ]


def geometry():
    checked = 0
    for q in (3, 5, 7, 11, 13):
        classes = plane(q)
        lines = [l for cl in classes for l in cl]
        for chosen in combinations(range(len(lines)), 2):
            assert (len(frozenset.union(*(lines[i] for i in chosen))) <= 2 * q - 1) == (
                chosen[0] // q != chosen[1] // q
            )
            checked += 1
        for chosen in combinations(lines, 3):
            assert len(frozenset.union(*chosen)) > 2 * q - 1
            checked += 1
    return checked


def incomparable():
    checks = 0
    for costs in ((1, 2, 3, 4, 5), (1, 1, 1, 1, 1), (3, 7, 9, 21, 22)):
        qs = range(len(costs))
        masks = [frozenset(s) for k in range(1, len(costs)) for s in combinations(qs, k)]
        for a, b in combinations(masks, 2):
            if a <= b or b <= a:
                continue
            budget = sum(costs[i] for i in a | b)
            assert any(sum(costs[i] for i in m) + min(costs[i] for i in m) <= budget
                       for m in (a, b))
            checks += 1
    return checks


def dp(w, q, starter):
    @lru_cache(None)
    def v(x, pro):
        live = [i for i in range(3) if x[i]]
        if not live:
            return 0
        if not pro:
            return min(v(tuple(n - (i == j) for j, n in enumerate(x)), True) for i in live)
        return max(sum(w[i] for i in move) + v(tuple(
            n - (i in move) for i, n in enumerate(x)), False)
                   for k in (1, 2) for move in combinations(live, k))
    return v((q, q, q), starter)


def prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    assert n < 2**64
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        t = pow(a, d, n)
        if t in (1, n - 1):
            continue
        for _ in range(s - 1):
            t = t * t % n
            if t == n - 1:
                break
        else:
            return False
    return True


def next_prime(n, used):
    while n in used or not prime(n):
        n += 1
    used.add(n)
    return n


def physical():
    q = 3
    used = set()
    points = [next_prime(1000, used) for _ in range(q * q)]
    lines = [l for cl in plane(q) for l in cl]
    named = [prod(points[i] for i in l) for l in lines]
    n = 4 * max(points)**(2 * q - 1)
    assert max(points)**(2 * q - 1) <= n < min(points)**(2 * q)
    linefree = set()
    for a, b in combinations(lines, 2):
        u = a | b
        if len(u) > 2 * q - 1:
            continue
        for k in range(1, len(u) + 1):
            for s in combinations(sorted(u), k):
                if all(not l.issubset(s) for l in lines):
                    linefree.add(prod(points[i] for i in s))
    bank, up = [], []
    for t in sorted(linefree, reverse=True):
        h = next_prime(n // (2 * t) + 1, used)
        carrier = t * h
        assert n // 2 < carrier <= n
        assert all(carrier % l for l in named)
        assert all(z % carrier for z in bank)
        assert all(carrier % z for z in up)
        bank.append(carrier)
        dummy = next_prime(n // 2 + 1, used)
        assert dummy <= n and all(z % dummy for z in bank)
        up.append(dummy)
    assert all(any(z % t == 0 for z in bank) for t in linefree)
    assert all(all(z % l for z in bank) and all(l % z for z in up) for l in named)
    return n, len(linefree)


if __name__ == "__main__":
    print("two- and three-line union checks", geometry())
    print("incomparable unions force an own-axis double", incomparable())
    for q in range(3, 14):
        for pfirst in (False, True):
            assert abs(dp((1, 1, 1), q, pfirst) - 2 * q) <= 1
            assert abs(16 * dp((2, 1, 1), q, pfirst) - 39 * q) <= 40
    for q in range(3, 301):
        t = (q - 3) // 5
        assert 3 * t * q + (2 * q - 1) * (t + 1) < q**2
    print("prepared weighted/unweighted exact count states", 11 * 2 * 2)
    print("uniform empty opener blocker bounds", 298)
    print("actual q=3 board and legal alternating prep pairs", physical())
