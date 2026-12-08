"""Check the oriented payoff normal form with independent finite recursions."""

import csv
from collections import defaultdict
from functools import lru_cache
from math import log
from pathlib import Path
from random import Random


def check(down, weights):
    n = len(down)
    up = [sum(1 << j for j, d in enumerate(down) if d >> i & 1) for i in range(n)]
    g = [x | y for x, y in zip(down, up)]

    @lru_cache(None)
    def wt(s):
        if not s:
            return 0
        i = (s & -s).bit_length() - 1
        return weights[i] + wt(s & (s - 1))

    @lru_cache(None)
    def end(s, p):
        if not s:
            return 0
        if p:
            return max(wt(s & down[i]) + end(s & ~down[i], False)
                       for i in range(n) if (s & up[i]) == 1 << i)
        return min(end(s & ~up[i], True) for i in range(n) if (s & down[i]) == 1 << i)

    @lru_cache(None)
    def actual(s):
        if not s:
            return 0, 0
        cs = [(wt(s & down[i]), weights[i], actual(s & ~g[i]))
              for i in range(n) if s >> i & 1]
        a = max(w + b for w, _, (_, b) in cs)
        b = min(w - own + a for w, own, (a, _) in cs)
        assert a == end(s, True) and b == end(s, False) and a >= b, (s, a, b)
        return a, b

    actual((1 << n) - 1)
    return actual.cache_info().currsize


def trace(n, who, line):
    k = log(n) ** 2
    cut = n / k
    down = set()
    divisors = 0
    for actor, x in line:
        for d in range(1, min(x, int(k)) + 1):
            if x % d == 0:
                divisors += 1
                if x // d > cut and (d > 1 or actor == "P"):
                    down.add(x // d)
    a, v = len(line), len(down)
    assert a <= 2 * v + 2 * int(cut) + 1 and v <= divisors
    if n in (180, 100000):
        print("trace:", n, who, a, v)


if __name__ == "__main__":
    rng = Random(872)
    count = 0
    for n in range(2, 23):
        xs = list(range(2, n + 1))
        down = [sum(1 << j for j, x in enumerate(xs) if y % x == 0) for y in xs]
        for w in [[1] * len(xs), [int(x > n / log(n) ** 2) for x in xs],
                  [rng.randrange(9) for _ in xs]]:
            count += check(down, w)
    print("arithmetic weighted live states:", count)
    count = 0
    for n in range(3, 15):
        for _ in range(20):
            down = [1 << i for i in range(n)]
            for i in range(n):
                for j in range(i):
                    if rng.random() < .19:
                        down[i] |= down[j]
            count += check(down, [rng.randrange(8) for _ in range(n)])
    print("random weighted poset states:", count)
    lines = defaultdict(list)
    path = Path(__file__).parents[1] / "a3-empirical" / "optimal_lines.csv"
    for r in csv.DictReader(path.open()):
        lines[int(r["n"]), r["starter"]].append((r["actor"], int(r["chosen"])))
    for (n, p), line in lines.items():
        trace(n, p, line)
