from fractions import Fraction as Q
from itertools import combinations


cores = [tuple(sorted(set(range(4)) - set(e))) for e in combinations(range(4), 2)]
padding = [(v, j) for v in range(4) for j in (4, 5)]
types = cores + padding
stars = [[i for i, e in enumerate(types) if v in e] for v in range(6)]
old = [10, 17, 4, 11, 9, 8]
C = 100
shift = Q(4 * C, 5)
W = [Q(5, 6) * w + C for w in old] + [
    Q(C, 2) + Q(5, 12) * sum(old[i] for i in stars[v] if i < 6) for v, j in padding
]
base = [Q(4, 5) * w for w in W]
stock = [1] * 6 + [2] * 8


def lifted(values):
    return [None if x is None else x + shift for x in values] + base[6:]


def actions(available):
    for i in available:
        for c in range(1, 5):
            yield [(i, c)]
    for star in stars:
        live = [i for i in star if i in available]
        for r in range(1, len(live)+1):
            for subset in combinations(live, r):
                yield [(i, 1) for i in subset]


def valid_static(p):
    allowed = {i for i, x in enumerate(p) if x is not None}
    assert all(0 <= p[i] <= W[i] for i in allowed)
    return all(sum((W[i] - p[i]) * n for i, n in c) <= max(p[i] for i, _ in c)
               for c in actions(allowed))


u = lifted([Q(20, 3), None, Q(8, 3), Q(95, 12), Q(41, 6), Q(16, 3)])
v = lifted([Q(43, 6), None, Q(8, 3), Q(25, 3), Q(6), Q(16, 3)])
q = [Q(34, 3) + shift if i == 1 else (2 * u[i] + 9 * v[i]) / 11
     for i in range(len(types))]
p = lifted([Q(85, 12), Q(34, 3), Q(8, 3), Q(33, 4), Q(37, 6), Q(16, 3)])
assert valid_static(u) and valid_static(v) and valid_static(p)
assert all(0 <= x <= w for x, w in zip(q, W))
assert max(sum((W[i] - q[i]) * n for i, n in c) for c in actions(range(len(types)))) == q[1]
cost = lambda prices: sum(x * y for x, y in zip(prices, stock))
assert cost(p) - cost(q) == Q(1, 66)
assert cost(p) == Q(7909, 6) and cost(q) == Q(43499, 33)

a = [Q(491 + j, 1000) for j in range(6)]
coords = {(j, i): (a[j] if i == 0 else 1-a[j]) for j in range(6) for i in range(2)}
faces = [{x for x in coords if x[0] not in omitted} for omitted in types]
assert len(set(coords.values())) == 12
assert all(len(face) == 8 and sum(coords[x] for x in face) == 4 for face in faces)
assert all(sum(coords[x] for x in faces[i] | faces[j])
           == (5 if set(types[i]) & set(types[j]) else 6)
           for i, j in combinations(range(len(types)), 2))
assert 2 * max(coords.values()) < Q(5, 4) < 3 * min(coords.values())
assert Q(1, 4) < min(coords.values())

print("type rewards:", W)
print("matching static and phased certificates:", cost(p), cost(q), "gap:", cost(p) - cost(q))
print("rank", len(faces[0]), "types", len(types), "star sizes", list(map(len, stars)))
