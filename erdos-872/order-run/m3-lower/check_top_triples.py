from fractions import Fraction as F
from itertools import product
from math import prod


lo = (269, 309, 417)
hi = (271, 311, 423)


def interval(pattern):
    return tuple(sum(k * a for k, a in zip(pattern, w)) for w in (lo, hi))


def bill(pattern, slot):
    return prod(pattern[j] for j in slot)


def main():
    stages = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0),
              (1, 1, 0), (1, 0, 1), (0, 1, 1))
    bounds = [interval(p) for p in stages]
    assert all(a[1] < b[0] for a, b in zip(bounds, bounds[1:]))
    assert bounds[-1][1] < 1000 and hi[2] < 2 * lo[0]
    assert lo[2] < 1000 - hi[0] - hi[1]
    assert 1000 - lo[0] - lo[1] < hi[2]
    slots = ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2))
    seen = []
    for slot in slots:
        targets = []
        for extreme in (lo, hi):
            feasible = [p for p in product(range(5), repeat=3)
                        if sum(k * z for k, z in zip(p, extreme)) <= 1000]
            targets.append(max(bill(p, slot) for p in feasible))
        assert targets[0] == targets[1]
        seen.append(targets[0])
    assert seen == [3, 3, 2, 2, 2, 1]
    assert prod(F(n, n + 1) for n in (*seen, 1)) == F(1, 24)
    print("ordered normalized-cost intervals, in thousandths", bounds)
    print("both extreme-cost pickup caps", seen)
    print("empty/total", F(1, 24), "empty/prepared", F(1, 12))


if __name__ == "__main__":
    main()
