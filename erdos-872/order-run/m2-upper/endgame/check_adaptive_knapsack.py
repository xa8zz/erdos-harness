from array import array
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


cost = (30, 51, 34)
w = (F(7, 4), F(2), F(3, 2))
cs = [c for c in product(range(4), repeat=3) if any(c) and dot(cost, c) <= 100]
upper = (F(21, 16), F(9, 8), F(9, 8))
static = ((F(11, 8), F(5, 4), F(1)), (F(11, 8), F(1), F(5, 4)))
assert all(dot(w, c) - dot(upper, c) <= upper[0] for c in cs)
assert all(dot(w, c) - dot(p, c) <= max(p[i] for i in range(3) if c[i])
           for p in static for c in cs)
maxcs = [c for c in cs if not any(c != d and all(x <= y for x, y in zip(c, d))
                                  for d in cs)]
assert set(maxcs) == {(1, 1, 0), (0, 1, 1), (1, 0, 2), (2, 0, 1), (3, 0, 0)}
assert all(dot((F(1, 2), 1, 1), p) == F(47, 16) for p in static)
assert dot((F(1, 2), 1, 1), upper) == F(93, 32)


def dp(n):
    dim = n + 1
    plane = dim * dim
    size = (n // 2 + 1) * plane
    p, s = array("h", [0]) * size, array("h", [0]) * size
    actions = [(c, dot(c, (plane, dim, 1)), dot(c, (7, 8, 6))) for c in cs]
    for h, a, b in product(range(n // 2 + 1), range(dim), range(dim)):
        z = h * plane + a * dim + b
        if not z:
            continue
        p[z] = max(g + s[z - off] for (ih, ia, ib), off, g in actions
                   if ih <= h and ia <= a and ib <= b)
        s[z] = min(p[z - off] for count, off in zip((h, a, b), (plane, dim, 1)) if count)
    for m in (8, 16, 32, 64):
        z = (m // 2) * plane + m * dim + m
        rate = m * F(93, 32)
        vals = (F(p[z], 4), F(s[z], 4))
        assert max(abs(v - rate) for v in vals) <= 4
        print(f"stocks=({m//2},{m},{m}) P={vals[0]}, S={vals[1]}, rate={rate}")


if __name__ == "__main__":
    print("ordinary pickup vectors:", len(cs), "maximal:", sorted(maxcs))
    dp(64)
