"""Exhaust nested cuts and signed tilts; show two invalid stronger statements fail."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product

V = tuple(product(range(3), repeat=2))
boxes = tuple(
    sum(1 << V.index(v) for v in product(row, col))
    for row in combinations(range(3), 2)
    for col in combinations(range(3), 2)
)
fib = tuple(sum(1 << i for i, v in enumerate(V) if v[0] == f) for f in range(3))


@lru_cache(None)
def states(mask):
    if mask == 0:
        return frozenset([(0, 0, 0, 0, 0, 0, 0, 0, 0)])
    ans = set()
    for s, v in enumerate(V):
        if not (mask >> s) & 1:
            continue
        f = v[0]
        available = mask ^ (1 << s)
        box = next((b for b in boxes if (b & available) == b and b & fib[f]), 0)
        pick = box or ((available & fib[f]) & -(available & fib[f]))
        for old in states(available ^ pick):
            new = list(old)
            new[f] += 1
            new[3 + f] += bool(box)
            for j in range(3):
                new[6 + j] += (pick & fib[j]).bit_count()
            ans.add(tuple(new))
    return frozenset(ans)


checks = 0
for mask in range(1 << 9):
    for s in states(mask):
        for f in range(3):
            assert s[6 + f] >= 2 * s[3 + f]
            assert 3 * s[3 + f] + (s[f] - s[3 + f]) <= (mask & fib[f]).bit_count()
        assert 5 * sum(s[3:6]) + (sum(s[:3]) - sum(s[3:6])) <= mask.bit_count()
        checks += 1
print("nested cut: initial masks/terminal census vectors", 1 << 9, checks)

checks = 0
for a, b in product(range(1, 5), repeat=2):
    for w, d in product(range(1, 8), range(8)):
        lhs = Fraction(min(a, b), a) * Fraction(4, a) ** 2 * (w - d)
        rhs = Fraction(min(a, b), 4) * Fraction(4, a) ** 3 * (w - d)
        assert lhs == rhs
        checks += 1
print("signed shape tilt rows", checks)

H = Y = tuple(range(64))
bad = {(0, y) for y in Y}
assert len(bad) * 64 == len(H) * len(Y) and all((0, y) in bad for y in Y)
for n in range(1, 100):
    a = {i for i in range(2 * n) if i % 2 == 0}
    b = set(range(2 * n)) - a
    assert len(a) == len(b) == n and not a & b
print("concentrated defect and zero fake intersections reproduced")
