from fractions import Fraction as F
from itertools import combinations, product


def check_diamond():
    edges = ((0, 1), (0, 2), (1, 2), (0, 3), (1, 3))
    weights = (F(1), F(7, 4), F(1), F(1), F(1))
    stock = (F(5, 4), F(1), F(5, 4), F(1), F(5, 4))
    floor = tuple(2 * w / 3 for w in weights)
    p = (F(5, 6), F(7, 6), F(2, 3), F(2, 3), F(2, 3))
    r = (F(2, 3), F(29, 24), F(2, 3), F(5, 6), F(2, 3))
    q = tuple((u + v) / 2 for u, v in zip(p, r))
    ed = tuple(range(5))
    menu = set()
    for counts in product(range(4), repeat=4):
        if sum(counts) > 3:
            continue
        sizes = [counts[i] * counts[j] for i, j in edges]
        menu.update(product(*(range(c + 1) for c in sizes)))
    for prices in (p, r):
        assert all(prices[i] >= floor[i] for i in ed)
        assert sum(prices[i] * stock[i] for i in ed) == F(109, 24)
        for c in menu:
            gain = sum((weights[i] - prices[i]) * c[i] for i in ed)
            assert gain <= max((prices[i] for i in ed if c[i]), default=F())
    assert max(sum((weights[i] - q[i]) * c[i] for i in ed) for c in menu) == F(55, 48)
    assert q[1] == F(57, 48)
    assert F(109, 24) - F(1, 3) * (q[1] - F(55, 48)) == F(163, 36)
    assert sum(floor[i] * stock[i] for i in ed) == F(13, 3)
    for witness in (0, 3, 4):
        d = tuple(F(int(i in (0, 3, 4)) + int(i == witness)) for i in ed)
        a = (F(1), F(2), F(1), F(), F())
        x, y = (F(5, 8), F()) if witness == 0 else (F(1, 2), F(1, 2))
        assert all(x * d[i] + y * a[i] <= stock[i] for i in ed)
        assert x / 3 + y / 12 == F(5, 24)
    for n in range(1, 201):
        for t in range(1, n + 1):
            assert max(t, n - 2 * t) * q[1] - t * F(55, 48) >= n * F(1, 72)
    return len(menu)


def check_components():
    tested = 0
    for x in (1, 2, 3):
        y = 6 - x
        edges = tuple(product(range(2), range(2, 5)))
        for n in range(1, len(edges) + 1):
            for graph in combinations(edges, n):
                for ks in product(range(3), repeat=5):
                    c = x * sum(ks[:2]) + y * sum(ks[2:])
                    b = max((i * ((c - i * x) // y) for i in range(c // x + 1)), default=0)
                    assert sum(ks[i] * ks[j] for i, j in graph) <= b
                    tested += 1
    return tested


if __name__ == "__main__":
    print("certified downward 5-type diamond pickup vectors", check_diamond())
    print("two-stage b-strike budget cases", 20100)
    print("bipartite rank-two donations against dedicated cap", check_components())
