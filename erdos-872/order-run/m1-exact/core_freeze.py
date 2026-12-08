"""Exact finite Hanner means and the core-first joint-carrier game."""

import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, log

from residual_realization import primes


def bits(s):
    while s:
        bit = s & -s
        yield bit.bit_length() - 1
        s ^= bit


class Thermo:
    def __init__(self, y, weights):
        unit = 1 << (y + 1)
        self.unit = unit
        down = [sum(1 << (d - 1) for d in range(1, x + 1) if not x % d) for x in range(1, y + 1)]
        up = [sum(1 << (d - 1) for d in range(x, y + 1, x)) for x in range(1, y + 1)]

        @lru_cache(None)
        def opts(s):
            left = tuple((s & ~down[i], (s & down[i] & weights).bit_count() * unit)
                         for i in bits(s) if (s & up[i]) == 1 << i)
            right = tuple(s & ~up[i] for i in bits(s) if (s & down[i]) == 1 << i)
            return left, right

        @lru_cache(None)
        def raw(s, t):
            left, right = opts(s)
            return (max(w + cold(ss, t)[1] - t for ss, w in left),
                    min(cold(ss, t)[0] + t for ss in right))

        @lru_cache(None)
        def cold(s, t):
            freeze, mean = thermo(s)
            return (mean, mean) if t >= freeze else raw(s, t)

        @lru_cache(None)
        def thermo(s):
            if not (s & weights):
                return 0, 0
            lo, hi = -1, weights.bit_count() * unit
            while hi - lo > 1:
                t = (hi + lo) // 2
                a, b = raw(s, t)
                if a <= b:
                    hi = t
                else:
                    lo = t
            a, b = raw(s, hi)
            assert a == b, (s, hi, a, b)
            return hi, a
        self.thermo = thermo
        self.cold = cold


def terminals(n, y, target):
    k = log(n) ** 2
    labels = primes(n)
    pp = set(labels)
    out = Counter()
    for p in labels:
        if p * y <= n or p <= isqrt(n):
            continue
        q = n // p
        if target == "heavy" and 2 * q <= y:
            continue
        if target == "child":
            weights = sum(1 << (r - 1) for r in range(2, q + 1) if r in pp and r * r > q)
        elif target == "grandchild":
            ws = set()
            for r in range(2, q + 1):
                if r not in pp or r * r <= q:
                    continue
                for t in pp:
                    if t <= q // r and t * t > q // r:
                        ws.add(r * t)
            weights = sum(1 << (r - 1) for r in ws)
        else:
            weights = sum(1 << (r - 1) for r in range(1, q + 1) if p * r > n / k)
        if weights:
            out[q, weights] += 1
    return out


def core(n, y, target="shell", relax=False, drill=False):
    terms = terminals(n, y, target)
    th = {w: Thermo(y, w) for _, w in terms}
    unit = 1 << (y + 1)
    universe = (1 << (y - 1)) - 1
    up = [sum(1 << (d - 2) for d in range(x, y + 1, x)) for x in range(2, y + 1)]
    masks = {sum(1 << (d - 2) for d in range(2, y + 1) if not x % d) for x in range(2, n + 1)}
    reached = {}

    @lru_cache(None)
    def phi(d):
        return sum(cnt * th[w].thermo(((d << 1) + 1) & ((1 << q) - 1))[1]
                   for (q, w), cnt in terms.items())

    @lru_cache(None)
    def value(d, u, p):
        a = universe & ~(d | u)
        if not a:
            return phi(d)
        if p:
            opts = {v & a for v in masks if (relax or not v & u) and v & a}
            assert opts
            biggest = [v for v in opts if not any(v != z and v & ~z == 0 for z in opts)]
            result = max(value(d | v, u, False) for v in biggest)
        else:
            opts = {z & a for i, z in enumerate(up) if a >> i & 1}
            biggest = [v for v in opts if not any(v != z and v & ~z == 0 for z in opts)]
            result = min(value(d, u | v, True) for v in biggest)
        if drill:
            reached[d, u, p] = result
        return result
    values = tuple(F(value(0, 0, side), unit) for side in [True, False])
    if drill:
        return reached, value, unit
    return values, value.cache_info().currsize, len(terms)


def star_check():
    n = 20
    for q in range(2, n + 1):
        mask = (1 << q) - 1
        atoms = [p for p in primes(q) if p * p > q]
        for cut in range(len(atoms)):
            w = sum(1 << (p - 1) for p in atoms[cut:])
            th = Thermo(q, w)
            sigma, mu = th.thermo(mask)
            assert sigma == mu and F(mu, th.unit) == F(len(atoms[cut:]) + 1, 4)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=300)
    ap.add_argument("--y", type=int, default=12)
    ap.add_argument("--score", choices=["shell", "heavy", "child", "grandchild"], default="shell")
    ap.add_argument("--stars", action="store_true")
    ap.add_argument("--drill", action="store_true")
    a = ap.parse_args()
    if a.stars:
        star_check()
        print("atom-star thermograph formula holds through q = 20")
    if a.drill:
        reached, _, unit = core(a.n, a.y, a.score, drill=True)
        _, relaxed, _ = core(a.n, a.y, a.score, True, drill=True)
        diffs = {state: relaxed(*state) - v for state, v in reached.items()}
        assert min(diffs.values()) >= 0
        state = max(diffs, key=diffs.get)
        print("positive differences", sum(v > 0 for v in diffs.values()), "of", len(diffs),
              "largest", F(diffs[state], unit))
        d, u, p = state
        print("D,U,next", [i + 2 for i in bits(d)], [i + 2 for i in bits(u)], "P" if p else "S",
              "values", F(reached[state], unit), F(relaxed(*state), unit))
    else:
        for relax in [False, True]:
            vals, states, pats = core(a.n, a.y, a.score, relax)
            print(a.n, a.y, a.score, "ignore-U" if relax else "legal-lcm", *vals, states, pats)
