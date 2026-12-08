"""Finite checks of the serial-row upper and frozen-price epoch estimate."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from random import Random


def serial(m, n, B, C, target):
    @cache
    def best(rows, rem, owned, done):
        if done == target:
            return 0
        if not rem:
            return owned + begin(rows, done + 1)
        rem -= 1

        @cache
        def distribute(i, k):
            if i == len(rows):
                return {()}
            return {(j, *tail) for j in range(min(k, C, n - rows[i]) + 1)
                    for tail in distribute(i + 1, k - j)}

        res = 0
        for x in range(min(C, B, rem) + 1):
            for a in distribute(0, B - x):
                after = tuple(sorted(y + z for y, z in zip(rows, a)))
                res = max(res, best(after, rem - x, owned + x, done))
        return res

    @cache
    def begin(rows, done):
        if done == target:
            return 0
        x = min(rows)
        return best(rows[1:], n - x, x, done)

    return begin((0,) * m, 0)


def main():
    count = 0
    for m in (3, 4, 5):
        for n in (3, 4):
            for C, B in ((1, 2), (1, 3), (2, 3)):
                for t in range(1, (m + 1) // 2 + 1):
                    got = serial(m, n, B, C, t)
                    lim = sum(Q(n * C, C + 1) + Q(B * j * n, (m - j) * (C + 1))
                              for j in range(t))
                    assert got <= lim
                    count += 1
    rng = Random(83209)
    epochs = 0
    for _ in range(400):
        m = rng.randrange(60, 150)
        prices = [rng.randrange(1, 81) for j in range(m)]
        b = rng.randrange(1, 8)
        h = b + rng.randrange(1, 12)
        S = P = 0
        mx = max(prices)
        for j in range(rng.randrange(1, 26)):
            if not prices:
                break
            if rng.random() < .9:
                S += prices.pop(prices.index(max(prices)))
            if len(prices) < h:
                break
            lose = sorted(prices, reverse=True)[:h][-b:]
            for v in lose:
                P += v
                prices.remove(v)
        assert b * S - P <= b * (h + 1) * mx
        epochs += 1
    print("exact relaxed serial-row games:", count, "frozen price epochs:", epochs)


if __name__ == "__main__":
    main()
