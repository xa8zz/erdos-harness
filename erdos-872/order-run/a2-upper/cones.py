"""Canonical self-rough cones and their negative log moments."""

from argparse import ArgumentParser
from array import array
from math import log


def least_factors(n):
    p = array("I", [0]) * (n + 1)
    for i in range(2, n + 1):
        if not p[i]:
            for j in range(i, n + 1, i):
                if not p[j]:
                    p[j] = i
    return p


def partition(n, p):
    q = array("I", [0]) * (n + 1)
    roots = []
    for t in range(2, n + 1):
        if p[t] * t > n and q[t] == 0:
            size = n // t
            roots.append(t)
            assert size * size < n
            for j in range(t, n + 1, t):
                assert q[j] == 0
                q[j] = size
    return roots, q


def check(n, audit):
    p = least_factors(n)
    roots, q = partition(n, p)
    if audit:
        for x in range(1, n + 1):
            s, largest_q = x, 0
            while s > 1:
                if p[s] * s > n:
                    largest_q = n // s
                s //= p[s]
            assert largest_q == q[x]
    moment = lambda c: sum(
        (n // t) * (log(2 * n) / log(2 * (n // t))) ** c for t in roots
    ) / n
    print(n, len(roots), q.count(0) - 1, *(f"{moment(c):.5f}" for c in (.01, .1, .3, .5)))


def check_dilation(limit):
    for n in range(2, limit + 1):
        p = least_factors(n)
        _, q = partition(n, p)
        f = [1] * (n + 1)
        for x in range(2, n + 1):
            f[x] = max(x * p[x], f[x // p[x]])
        assert sum(v <= n for v in f[1:]) == q.count(0) - 1
        for a in range(2, n + 1):
            X = n // a
            small = sum(v < a for v in q[1:])
            uncovered = sum(v <= n for v in f[1:X + 1])
            assert small <= n - a * (X - uncovered), (n, a, small, uncovered)
    print(f"all dilations pass: 2 <= A <= N <= {limit}")


if __name__ == "__main__":
    args = ArgumentParser()
    args.add_argument("sizes", type=int, nargs="*", default=[32, 127, 1000, 10000, 100000, 1000000])
    args.add_argument("--audit", action="store_true")
    args.add_argument("--dilation", type=int, default=0)
    opts = args.parse_args()
    print("N #roots #uncovered M(.01) M(.1) M(.3) M(.5)")
    for n in opts.sizes:
        check(n, opts.audit)
    if opts.dilation:
        check_dilation(opts.dilation)
