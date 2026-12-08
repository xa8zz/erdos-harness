from fractions import Fraction as F
from itertools import combinations, product


def subsets(mask):
    selected = mask
    while True:
        yield selected
        if not selected:
            return
        selected = (selected - 1) & mask


def decoded(weights, mask, capacity):
    words, block = [], []
    for i, weight in enumerate(weights):
        if mask & (1 << i):
            block.append(i)
            capacity -= weight
            if capacity < weight:
                words.append(tuple(block))
                block = []
    return tuple(words)


def prefix_cases():
    weights = (17, 15, 13, 12, 11, 9, 9, 8, 7, 6, 5, 3, 2)
    masks = range(1 << len(weights))
    cost = [sum(weights[i] for i in range(len(weights)) if mask >> i & 1) for mask in masks]
    checks = repeated = multiple = rank4 = 0
    for capacity in range(20, 65):
        feasible = {m: decoded(weights, m, capacity) for m in masks if cost[m] <= capacity}
        for witness, heads in feasible.items():
            for g in subsets(witness):
                prefix = feasible[g]
                assert prefix == heads[:len(prefix)]
                checks += 1
                repeated += bool(g & (1 << 5) and g & (1 << 6))
                multiple += len(prefix) > 1
                rank4 += any(len(h) >= 4 for h in prefix)
    assert min(checks, repeated, multiple, rank4) > 0
    weights = (7, 6, 5, 4)
    assert decoded(weights, 15, 25) == ((0, 1, 2, 3),)
    for i, j in product((0, 1), (2, 3)):
        assert 2 * (weights[i] + weights[j]) < 25
        assert not decoded(weights, (1 << i) | (1 << j), 25)
    assert weights[0] + weights[3] == weights[1] + weights[2]
    return checks, repeated, multiple, rank4


def cash_cases():
    checks = net_breaks = selected_breaks = 0
    for n, m in product(range(1, 5), repeat=2):
        for a, b in product(range(1, 5), repeat=2):
            mass = a*n + b*m
            for ha, hb in product(range(n + 1), range(m + 1)):
                error = a*ha + b*hb
                chi = F(mass - error, mass)
                for da, db in product((0, 1, 5), (0, 2, 8)):
                    debit = da + db
                    sections = (a*(n - ha) - da, b*(m - hb) - db)
                    actual = sum(sections)
                    assert actual == chi*mass - debit
                    checks += 1
                    net_breaks += chi*(mass - debit) > actual
                    selected_breaks += sum(max(0, s) for s in sections) > max(0, actual)
    assert min(checks, net_breaks, selected_breaks) > 0
    return checks, net_breaks, selected_breaks


def signed_tree(values):
    a, b, c, d = values
    return min(max(a + b, c), max(b - d, a + c), (c + d)/2)


def tilt_cases():
    checks = varying = 0
    for roots in combinations(range(2, 8), 4):
        largest = max(roots)
        for raw in product((-8, -1, 1, 5), repeat=4):
            signed = [F(x) for x in raw]
            moved = [x*r/largest/r for x, r in zip(signed, roots)]
            assert all(m == x/largest for x, m in zip(signed, moved))
            assert signed_tree(moved) == signed_tree(signed)/largest
            varying += len({F(r, largest) for r in roots}) > 1
            checks += 1
    return checks, varying


if __name__ == "__main__":
    print("prefix/superinteger comparisons; repeated-bin, multihead, rank4+:", *prefix_cases())
    print("signed haircut cases; signed-net and selected-positive failures:", *cash_cases())
    print("whole-tree common residual tilts; heterogeneous child factors:", *tilt_cases())
