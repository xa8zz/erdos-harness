"""Finite checks for the star reserve, clone shadow, and static restart diagnostic."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
from random import Random


def legal(history, x, n):
    return 1 < x <= n and all(x % y and y % x for y in history)


def history_ok(history, n):
    return all(legal(history[:i], x, n) for i, x in enumerate(history))


def shadow_witnesses():
    f, g, q = 101, 103, 107
    old = [16 * f * g * pair for pair in (3 * 5, 7 * 11)]
    new = [8 * q * r * pair for r in (f, g) for pair in (3 * 7, 5 * 11)]
    passes = [500000003, 500000009, 500000041, 500000057, 500000069]
    hist = []
    for i, x in enumerate(old + new):
        hist += [x] + passes[i : i + 1]
    attack, carrier = f * g * 3 * 7, q * f * g * 3 * 7
    assert history_ok(hist + [attack], 10**9) and legal(hist, carrier, 10**9)
    assert not legal(hist + [attack], carrier, 10**9)
    assert all(x % attack for x in old + new)
    assert all(any(x % (q * r * p) == 0 for x in new) for r in (f, g) for p in (3, 5, 7, 11))
    assert all(any(x % (f * g * p) == 0 for x in old) for p in (3, 5, 7, 11))

    n, prefix, targets = 900, [126, 693, 819, 308, 364], [462, 546]
    last_moves = [25, 429]
    carriers = []
    for last in last_moves:
        hist = prefix + [last]
        assert history_ok(hist, n) and all(legal(hist, x, n) for x in targets)
        assert [[z for z in range(2, x) if not x % z and legal(hist, z, n)] for x in targets] == [[66], [78]]
        carriers.append([z for z in range(2, n + 1) if legal(hist, z, n) and not z % 66 and not z % 78])
    assert carriers == [[858], []]
    return attack, carrier, carriers


def endpoint_value_witness():
    n, high, donor = 100000, (97, 101), (89, 103, 107, 109)
    targets = [6 * d * p for p in high for d in donor]
    guards = [576 * d for d in donor] + [a * d * p for d, p, a in product(donor, high, (8, 9))]
    assert len(set(guards)) == 20 and min(guards + targets) > n // 2
    neutral = [x for x in range(50001, n) if all(x % k for k in range(2, int(x**0.5) + 1))][:20]
    blocker = high[0] * high[1]
    for last in (neutral[-1], blocker):
        hist = [y for pair in zip(guards, neutral[:-1] + [last]) for y in pair]
        assert history_ok(hist, n)
        assert [x for x in range(2, blocker) if blocker % x == 0 and legal(hist[:-1], x, n)] == []
        assert all(legal(hist, target, n) for target in targets)
        for p in high:
            for d in donor:
                target = 6 * d * p
                live_divs = [x for x in range(2, target) if not target % x and legal(hist, x, n)]
                assert live_divs == [6 * p]
        assert legal(hist, 6 * blocker, n) == (last != blocker)
        assert [x for x in range(2, n + 1) if all(not x % (6 * p) for p in high) and legal(hist, x, n)] == (
            [] if last == blocker else [6 * blocker]
        )
    return targets, blocker, 6 * blocker


def reverse_faces():
    moments = 0
    for d in range(2, 7):
        hi = frozenset(range(d))
        supports = [frozenset(x) for k in range(1, d) for x in combinations(hi, k)]
        for copies in [1, 2]:
            active = {(u, a) for u in supports if len(u) == d - 1 for a in range(copies)}
            removed = []
            for u in sorted(supports, key=len, reverse=True):
                for a in range(copies):
                    assert (u, a) in active
                    active.remove((u, a))
                    assert all(b != a or not u <= v for v, b in active)
                    active.update((u - {i}, a) for i in u if len(u) > 1)
                    removed.append((u, a))
            assert not active and len(removed) == copies * (2**d - 2)
            moments += 1
    return moments


def regularization():
    rng = Random(20261208)
    k, m, q, D = 3, 7, 11, 7
    vertices = list(product(range(k), range(m)))
    edges = [{(j, (b + j * a) % m) for j in range(k)} for a, b in product(range(m), repeat=2) if rng.randrange(5)]
    degrees = {v: sum(v in e for e in edges) for v in vertices}
    result = [
        frozenset((v, j, x) for v in e)
        for j, x, e in product(range(k), range(q), edges)
    ]
    for v in vertices:
        for a, x in product(range(D - degrees[v]), range(q)):
            result.append(frozenset((v, j, (x + j * a) % q) for j in range(k)))
    pairs, deg = set(), {}
    for e in result:
        for pair in combinations(sorted(e), 2):
            assert pair not in pairs
            pairs.add(pair)
        for v in e:
            deg[v] = deg.get(v, 0) + 1
    assert len(deg) == len(vertices) * k * q and set(deg.values()) == {D}
    return len(edges), len(result), len(deg), D


def local_tables():
    rng = Random(872)
    checked = 0
    for L in range(2, 13):
        grid = set(product(range(L), repeat=2))
        for r in range(min(2 * L, len(grid))):
            old = set(rng.sample(sorted(grid), r))
            dead, down = set(old), set()
            dead.add(rng.choice(sorted(grid)))
            rest = {x for x, _ in dead}
            proposals = [(set(range(L)) - rest, set(range(L)))] + [({x}, None) for x in sorted(rest)]
            used = 0
            for rows, cols in proposals:
                if cols is None:
                    (x,) = rows
                    cols = {y for y in range(L) if (x, y) not in dead}
                take = set(product(rows, cols))
                if not take:
                    continue
                assert not take & dead
                down |= take
                used += 1
                rem = grid - dead - down
                if rem:
                    dead.add(rng.choice(sorted(rem)))
            assert used <= r + 2 and dead | down == grid
            checked += 1
    return checked


def quantile_checks():
    weights, k = [6, 3, 5, 1, 4, 2, 7, 8], 2
    cells = [0, 0, 0, 0, 1, 1, 1, 1]
    hist = 0

    def rec(A, W, L):
        nonlocal hist
        if not A:
            for t in weights:
                w, l = (sum(weights[x] >= t for x in a) for a in (W, L))
                assert k * l <= w + k * (len(set(cells)) + 1)
            hist += 1
            return
        x = max(A, key=weights.__getitem__)
        picks = sorted((y for y in A if cells[x] == cells[y]), key=weights.__getitem__, reverse=True)[:k]
        rem = A - set(picks)
        rec(rem, W | set(picks), L)
        for y in rem:
            rec(rem - {y}, W | set(picks), L | {y})

    A = set(range(len(weights)))
    rec(A, set(), set())
    for y in A:
        rec(A - {y}, set(), {y})
    return hist


def diluted_rectangle_obstruction():
    rng = Random(872)
    q, rows = 61, 24
    edges = [tuple((j, (b + j * a) % q) for j in range(3)) for b, a in product(range(q), repeat=2)]
    vertices = list(product(range(3), range(q)))
    bits = [rng.randrange(2) for _ in edges]
    labels = [{v: rng.randrange(2) for v in vertices} for _ in range(rows)]
    owned = []
    for c in labels:
        result = []
        for e, bit in zip(edges, bits):
            vals = [c[v] for v in e]
            result.append(int(vals[0] == bit) if len(set(vals)) == 1 else rng.randrange(2))
        owned.append(result)
    smallest, checked = len(vertices), 0
    for f, g in product(range(rows), repeat=2):
        if f == g:
            continue
        B = {v for v in vertices if not labels[f][v] and labels[g][v]}
        contained = [i for i, e in enumerate(edges) if all(v in B for v in e)]
        assert contained and not any(owned[f][i] and owned[g][i] for i in contained)
        smallest, checked = min(smallest, len(B)), checked + 1
    return checked, smallest, len(vertices), len(edges)


def inverse_cube_floor(p, q, M):
    lo, hi = 0, M + 1
    while hi - lo > 1:
        x = (hi + lo) // 2
        if x**3 * p <= M**3 * q:
            lo = x
        else:
            hi = x
    return lo


def static_cutoff():
    N, M, hi = 10000, 10**6, 7910
    T = Q(hi, N) ** 3
    total = Q(0)
    for j in range(2, hi + 1):
        t = Q(j, N) ** 3
        den = 1 + 2 * t
        lo = inverse_cube_floor(den.numerator, den.denominator, M)
        exp = sum((-t) ** k / factorial(k) for k in range(6))
        total += Q(3 * lo, 2 * N * M) * exp
    assert total > Q(10013, 10000) and 2 + 1 / T > 4
    return T, 2 + 1 / T, total


if __name__ == "__main__":
    print("old-/new-child shadow attack, carrier, 900-board joint openers:", shadow_witnesses())
    print("actual endpoint 4-vs-3 witness (targets, blocker, unique joint opener):", endpoint_value_witness())
    print("fixed-support first/second-moment reverse-peel checks:", reverse_faces())
    print("regularization (original edges, final edges, final vertices, degree):", regularization())
    print("singly routed pair tables, old-cell quantile histories:", local_tables(), quantile_checks())
    print("adaptive rectangle masks (no-common pairs, min |B|, labels, packs):", diluted_rectangle_obstruction())
    t, omega, val = static_cutoff()
    print("static only: cutoff T, minimum growth, exact tilted lower, decimal:", t, omega, val, float(val))
