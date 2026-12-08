from itertools import combinations, combinations_with_replacement


def b3(k):
    return k//3 * ((k+1)//3) * ((k+2)//3)


def reduce(costs, H):
    y = [1]*len(costs)
    total = lambda: sum(y[i]*y[j]*y[k] for i, j, k in H)
    initial = total()
    while sum(bool(x) for x in y) > 3:
        live = [i for i, v in enumerate(y) if v]
        support = [e for e in H if all(y[k] for k in e)]
        i, j = next(pair for pair in combinations(live, 2)
                    if not any(set(pair) <= set(e) for e in support))
        def marginal(i):
            return sum(y[a]*y[b] for e in support if i in e
                       for a, b in [tuple(k for k in e if k != i)])
        if marginal(i) < marginal(j):
            i, j = j, i
        old = total()
        y[i] += y[j]
        y[j] = 0
        assert total() >= old
    assert initial <= total() <= b3(len(costs))


if __name__ == "__main__":
    count = tags = 0
    for L in (5, 6, 7, 8):
        for costs in combinations_with_replacement(range(1, 8), L):
            buckets = {}
            for e in combinations(range(L), 3):
                a, b, c = (costs[i] for i in e)
                if a < b < c:
                    buckets.setdefault(a+b+c, []).append(e)
            for H in buckets.values():
                reduce(costs, H)
                count += 1
                tags += len(H)
    print("nonempty tied triple families and labeled captures:", count, tags)
