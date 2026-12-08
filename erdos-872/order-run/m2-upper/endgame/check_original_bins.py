from fractions import Fraction as F
from itertools import product


def heads(budget, xs):
    current = []
    out = []
    for x in sorted(xs, reverse=True):
        current.append(x)
        budget -= x
        if budget < x:
            out.append((tuple(current), budget))
            current = []
    assert not current
    return out


def same_exit():
    count = 0
    for m in (128, 256):
        q, p = m // 16, 3 * m
        for u, v, E in product(range(1, q), range(m // 4, m // 2 + 1),
                               ((11 * m, 14 * m), (12 * m, 13 * m))):
            d = 64 * m - sum(E) - p - v
            h = heads(64 * m, (*E, p, d, v - u))
            assert len(h) == 4
            assert all(w >= q for _, w in h[:-1]) and h[-1][1] == u
            assert h[0][0] == (d,) and h[1][0] == tuple(sorted(E, reverse=True))
            assert d + v - u + sum(E) + p == 64 * m - u
            count += 1
    return count


def max_source():
    n = 0
    for size, top in product((8, 16, 32), (1, 2, 13)):
        for shift in range(size):
            ys = tuple(range(size))
            prices = [[top if (x + shift + a) % 2 == 0 else 1 for x in ys]
                      for a in range(2)]
            for f in (1, top):
                assert all(sum(x >= f for x in B) >= size // 2 for B in prices)
            assert all(F(sum(B), size) >= F(1, 2) * top for B in prices)
            if top > 1:
                assert not any(prices[0][x] == prices[1][x] == top for x in ys)
            n += 1
    return n


if __name__ == "__main__":
    print(same_exit(), "exact index-sum four-head lifts;",
          max_source(), "max-source envelopes passed")
