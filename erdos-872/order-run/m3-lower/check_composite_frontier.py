"""Exact finite checks of shared projection roles and the two-count block book."""

from fractions import Fraction as F
from itertools import accumulate
from math import prod
from random import Random


def head(budget, logs):
    logs = sorted(logs, reverse=True)
    if logs and 2 * logs[0] > budget:
        return tuple(logs[:1])
    if len(logs) >= 2 and logs[0] + 2 * logs[1] > budget:
        return tuple(logs[:2])
    return ()


def shared():
    hit, n = (61, 3), 10_000_000
    roots = [(3001, 61), (3011, 61), (4001,), (277, 193)]
    for expected in roots:
        fs = sorted(set(hit + expected), reverse=True)
        assert prod(fs) <= n and prod(fs) % 183 == 0
        r = fs[:1] if fs[0] ** 2 > n else fs[:2] if fs[0] * fs[1] ** 2 > n else []
        assert tuple(r) == expected
    assert hit[0] ** 2 <= n and hit[0] * hit[1] ** 2 <= n
    return len(roots)


def profile(rng, bulk):
    R, heads = [F(1)], []
    dimer = rng.randrange(bulk)
    for h in range(bulk + 1):
        u = F(rng.randrange(3, 26), 100) if h < bulk else F(1, 10000)
        if h == dimer:
            lo, hi = (1 - u) / 2, min(F(1, 2), 1 - 2 * u)
            a = lo + (hi - lo) * F(rng.randrange(1, 32), 32)
            row = (a, 1 - u - a)
        else:
            row = (1 - u,)
        heads.append(tuple(R[-1] * s for s in row))
        R.append(R[-1] * u)
    return heads, R


def audit(rng, heads, R):
    D, A, W = len(heads), R[-1], F(3, 7)
    atom = [s for row in heads for s in row]
    B, ranks = len(atom), list(map(len, heads))
    cut = list(accumulate(ranks, initial=0))
    g = [F(rng.randrange(27, 60), 65) for _ in heads]
    T = [2 ** r * R[h + 1] / R[h] / g[h] for h, r in enumerate(ranks)]
    G = prod(g)
    low = [A * F(j, 17) for j in (2, 6, 9)]
    p = [F(2, 11), F(4, 19), F(7, 23)]
    E = sum(2 ** (len(low) - i) * v * s for i, (v, s) in enumerate(zip(p, low)))
    z = E / (W * A)
    C = rng.randrange(5, 27)
    intro = [next(h for h in range(D) if R[h] <= C * s) for s in atom]
    ev = [(1 - R[h], 1, i, 0, "intro") for i, h in enumerate(intro)]
    costs, proper, exact_mixed = [], [0] * D, F(0)
    for mask in range(1 << B):
        present = [s for i, s in enumerate(atom) if mask >> i & 1]
        cost = sum(present, F(0))
        costs.append(cost)
        h = 0
        while h < D:
            decoded = head(R[h], present)
            if not decoded:
                break
            assert decoded == heads[h]
            for s in decoded:
                present.remove(s)
            h += 1
        if h < D:
            assert cost + A <= 1 - min(heads[h]) and cost + A < 1 - R[h + 1]
            proper[h] += 1
            exact_mixed += E * prod(g[:h]) / min(heads[h])
        if mask:
            i = mask.bit_length() - 1
            if not present:
                ev.append((cost, 0, i, mask, "half"))
            elif R[h] <= C * atom[i]:
                ev.append((cost, 0, i, mask, "near"))
            else:
                assert h < intro[i]
    for h in range(D):
        assert proper[h] == (2 ** ranks[h] - 1) * 2 ** (B - cut[h + 1])
    costs.sort()
    if min(y - x for x, y in zip(costs, costs[1:])) <= 10 * A:
        return None
    observed, born = set(), set()
    for _, _, i, mask, kind in sorted(ev):
        if kind == "intro":
            assert i not in observed
            born.add(i)
        else:
            assert i in born
            observed.update(j for j in range(B) if mask >> j & 1)
    face = sum((2 ** ranks[h] - 1) * R[h + 1] / (min(heads[h]) * g[h])
               * prod(T[h + 1:]) for h in range(D))
    assert exact_mixed / (W * G) == z * face

    Ep = E * F(2 ** B, 2 ** D)
    S = F(0)
    for h, row in enumerate(heads):
        Ph = W * prod(g[h + 1:]) / 2 ** D
        for j, s in enumerate(row):
            Ep += 2 ** (cut[h] + j + 1) * Ph * s
            S += (2 ** (j + 1) * s / R[h]) * prod(T[:h]) / g[h]
    assert Ep * 2 ** D / (W * G) == z * prod(T) + S
    return len(ev), len(costs), sum(proper)


if __name__ == "__main__":
    rng = Random(872)
    rows = [audit(rng, *profile(rng, d)) for d in range(2, 7) for _ in range(20)]
    good = [r for r in rows if r is not None]
    assert len(good) >= 85
    print(shared(), "actual targets / shared exterior hit 183 at 10^7")
    print(len(good), "signed-gap macros /", len(rows), "sampled")
    print(*map(sum, zip(*good)), "ordered events, high subset sums, mixed-mask prices")
