"""Finite falsification tests for the fixed transverse-profile theorem."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random
import sys


def finite(costs, types, budget):
    d = max(types) + 1
    vs = [s for s in range(1, 1 << len(costs))
          if sum(a for i, a in enumerate(costs) if s >> i & 1) <= budget]
    target = [
        all(sum(1 for i in range(len(costs)) if s >> i & 1 and types[i] == j) == 1
            for j in range(d)) for s in vs]
    w = sum(1 << i for i, t in enumerate(target) if t)
    dn = [sum(1 << i for i, t in enumerate(vs) if t & ~s == 0) for s in vs]
    up = [sum(1 << i for i, t in enumerate(vs) if s & ~t == 0) for s in vs]

    @lru_cache(None)
    def val(s):
        if not s & w:
            return 0, 0
        p, q = [], []
        for i in range(len(vs)):
            if not s >> i & 1:
                continue
            if (s & up[i]).bit_count() == 1:
                p.append((s & dn[i] & w).bit_count() + val(s & ~dn[i])[1])
            if (s & dn[i]).bit_count() == 1:
                q.append(val(s & ~up[i])[0])
        return max(p), min(q)
    return val((1 << len(vs)) - 1), sum(target), val.cache_info().currsize


def discrepancy_trials():
    rng = Random(872)
    n = 6
    tests = [[s >> i & 1 for i in range(n)] for s in range(1 << n)]
    checks = 0
    for _ in range(35):
        graph = [[0] * n for _ in range(n)]
        for a in range(n):
            for b in range(a):
                graph[a][b] = graph[b][a] = rng.randrange(2)
        z = [[2 * graph[a][b] - int(a != b) for b in range(n)] for a in range(n)]
        deficit = 0
        for l in tests:
            sums = [sum(z[a][b] * l[a] for a in range(n)) for b in range(n)]
            deficit = max(deficit, -sum(min(0, x) for x in sums))
        h = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
        l = sum(h[a][b] * h[aa][b] for b in range(n) for a in range(n) for aa in range(n))
        assert l * n >= sum(map(sum, h)) ** 2
        cart = sum(z[a][aa] * h[a][b] * h[aa][b] for b in range(n)
                   for a in range(n) for aa in range(n))
        assert cart >= -n * deficit
        checks += 1
    return checks


def weighted_prefix():
    rng = Random(8723)
    for _ in range(500):
        n, k, q = rng.randrange(20, 100), rng.randrange(2, 6), rng.randrange(7, 15)
        w = [rng.randrange(51) for _ in range(n)]
        alive = list(range(n))
        gains = 0
        if rng.randrange(2):
            alive.pop(rng.randrange(len(alive)))
        while len(alive) >= q:
            a = rng.sample(sorted(alive, key=lambda i: -w[i])[:q], k)
            gains += sum(w[i] for i in a)
            alive = [i for i in alive if i not in a]
            if alive:
                alive.remove(max(alive, key=lambda i: w[i]))
        assert gains >= F(k, k + 1) * sum(w) - (q + k + 1) * max(w)


if __name__ == "__main__":
    for m, k in product(range(2, 6), range(1, 4)):
        if k > m:
            continue
        val, count, _ = finite([1] * m, [0] * m, k)
        assert val == (m - m // (k + 1), m - (m + k) // (k + 1)) and count == m
    print("one-pool finite formulas passed; (2A,1B)-box checks:", discrepancy_trials())
    weighted_prefix()
    print("500 greedy quantile weight checks passed")
    cases = [(2, 2), (2, 3), (3, 3)] + ([(3, 4)] if "--deep" in sys.argv else [])
    for a, b in cases:
        v, tot, states = finite([27] * a + [41] * b, [0] * a + [1] * b, 100)
        print(f"finite 27/41 cost pools {a},{b}, {tot} targets: {v}, {states} states")
