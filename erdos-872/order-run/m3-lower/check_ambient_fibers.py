from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def pullbacks():
    n = 0
    for shape in ((2, 3, 2), (3, 2, 4), (2, 2, 2, 3)):
        axes = list(range(len(shape)))
        entire = list(product(*(range(x) for x in shape)))
        for r in range(1, len(shape) + 1):
            for cut in combinations(axes, r):
                observed = list(product(*(range(shape[i]) for i in cut)))
                for mode in range(1, 4):
                    bad = {q for j, q in enumerate(observed) if j % (mode + 1) == 0}
                    lift = [q for q in entire if tuple(q[i] for i in cut) in bad]
                    assert F(len(lift), len(entire)) == F(len(bad), len(observed))
                    for w in (F(1, 11), F(19, 7)):
                        assert w * len(lift) == w * len(bad) * prod(
                            shape[i] for i in axes if i not in cut
                        )
                        n += 1
    return n


def exceptional():
    n = 0
    for h, y in product(range(2, 9), range(2, 12)):
        all_labels = list(product(range(h), range(y)))
        for m in range(1, h):
            bad = {p for p in all_labels if p[0] < m}
            assert F(len(bad), h * y) == F(m, h)
            for selected in range(m):
                assert sum((selected, j) in bad for j in range(y)) == y
            n += 1
    return n


def marginal_prices():
    n = 0
    for h, y, z in product(range(2, 10), range(2, 8), range(2, 6)):
        bad = {(i, j) for i in range(h) for j in range(y) if (3 * i + j) % 5 == 0}
        baseline = F(31, 7)
        total_slots = h * y
        full_donors = total_slots * z
        price = baseline / z
        assert price * full_donors == baseline * total_slots
        cost = sum(price for i, j, k in product(range(h), range(y), range(z))
                   if (i, j) in bad)
        assert cost == F(len(bad), total_slots) * price * full_donors
        n += 1
    return n


if __name__ == "__main__":
    print("whole-profile projection and price pullbacks", pullbacks())
    print("concentrated selected-fiber counterexamples", exceptional())
    print("fake normalized-edge incidence bills", marginal_prices())
