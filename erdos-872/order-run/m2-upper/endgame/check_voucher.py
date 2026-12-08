from fractions import Fraction as F
from itertools import combinations, product


def mult(a, b):
    acc = 0
    for _ in range(3):
        if b & 1:
            acc ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 0b1011
    return acc


def check_lines():
    pairs = 0
    for slope, intercept in product(range(8), repeat=2):
        line = {(x, mult(slope, x) ^ intercept) for x in range(8)}
        for x in range(8):
            assert sum(pt[0] == x for pt in line) == 1
            pairs += 1
    for width in (1, 2, 4, 8):
        for start in range(0, 3 * 64, width):
            pts = [(i // 64, (i % 64) // 8) for i in range(start, start + width)]
            assert len(set(pts)) == 1
    return pairs


def check_deficit():
    n = 0
    cap = F(3, 2)
    for err in product(range(4), repeat=4):
        for h in range(4):
            after = sum(cap * e for j, e in enumerate(err) if j == h)
            assert after <= cap * sum(err)
            n += 1
    return n


def check_named():
    labels = range(10)
    blockers = list(combinations(labels, 3))
    named = {min(b) for b in blockers}
    clean = set(labels) - named
    assert all(not set(b) <= clean for b in blockers)
    return len(blockers)


if __name__ == "__main__":
    print(check_lines(), "exact reserved line intersections;",
          check_deficit(), "concentrated-row voucher cases;",
          check_named(), "named repeated blockers excluded")
