from fractions import Fraction as F
from itertools import product
from math import comb, prod


def shorten():
    q = F(1, 256)
    long = [(1, F(1, 3))] * 6
    short = [(1, F(1, 4)), (5, F(4, 729))]
    assert prod(u for _, u in long) == prod(u for _, u in short)
    for seq in (long, short):
        assert prod(u for _, u in seq[:-1]) >= q > prod(u for _, u in seq)
        assert all(r * u < 1 - u for r, u in seq)
    n = 0
    for mods in product((False, True), repeat=5):
        tokens = [long, long] + [short if z else long for z in mods] + [long] * 4
        K = 2
        flat = [(len(tokens) - t - 1, len(seq) - i - 1, i, r, u)
                for t, seq in enumerate(tokens) for i, (r, u) in enumerate(seq)]
        for h, (j, k, p, r, _) in enumerate(flat):
            assert r <= K + F(min(k, p), 8) + F(3, 2) * max(0, j - 2)
            s = sum(z[3] for z in flat[h:h + 3])
            assert s <= 3 * K + F(3 * (k + 2), 8) + F(9, 2) * max(0, j - 2)
            assert prod(z[4] for z in flat[h + 1:]) <= F(1, 2)**k * q**j
            n += 1
    return n


if __name__ == "__main__":
    ratios = [F(comb(3*k, k), 1) / F(31, 5)**k for k in (100, 150, 200, 250)]
    assert all(y > x for x, y in zip(ratios, ratios[1:]))
    print(shorten(), "exact shortened-token end-envelope checks; high-lookahead growth confirmed")
