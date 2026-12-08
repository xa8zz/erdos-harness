"""Check the optimal-allocation inequality, including every tied optimum."""

from itertools import combinations_with_replacement


def allocations(costs, cap):
    if not costs:
        yield (), 1
        return
    x, xs = costs[0], costs[1:]
    for k in range(1, (cap - sum(xs)) // x + 1):
        for rest, p in allocations(xs, cap - k * x):
            yield (k,) + rest, k * p


def check():
    profiles = optima = 0
    for m in range(1, 6):
        for costs in combinations_with_replacement(range(1, 8), m):
            for cap in range(sum(costs), 26):
                values = list(allocations(costs, cap))
                best = max(p for _, p in values)
                for counts, p in values:
                    if p != best:
                        continue
                    assert all(8 * m * k * x >= cap - sum(costs) for k, x in zip(counts, costs))
                    optima += 1
                profiles += 1
    print(profiles, "integer cost profiles;", optima, "optimal vectors")


if __name__ == "__main__":
    check()
