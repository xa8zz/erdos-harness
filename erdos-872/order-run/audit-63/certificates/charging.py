"""Finite stress checks for the weighted Wijaya argument; not used by Lean."""

from fractions import Fraction
from functools import cache
from math import isqrt


LAMBDA = Fraction(5, 4)


def tags(n):
    def least_prime(d):
        return next((p for p in range(2, isqrt(d) + 1) if d % p == 0), d)

    return [d for d in range(2, n + 1) if d * least_prime(d) > n]


def check_play(n):
    board = frozenset(range(2, n + 1))
    family = set(tags(n))
    hits = {x: {d for d in family if x % d == 0} for x in board}
    removes = {x: {d for d in board if x % d == 0 or d % x == 0} for x in board}
    weight = {d: LAMBDA ** (len(hits[d]) - 1) * (n // d) for d in family}

    @cache
    def play(chosen, live, prolonger, s):
        touched = set().union(*(hits[x] for x in chosen))
        total = sum(weight[d] for d in touched)
        p = total - s
        assert p <= Fraction(8, 3) * (s + Fraction(n, 2))
        assert total <= n + LAMBDA * p
        assert total <= 16 * n
        assert sum(LAMBDA ** len(hits[x]) for x in chosen) <= 5 * n
        moves = live
        if not prolonger and (available := live & family):
            maximum = max(weight[d] for d in available)
            moves = {d for d in available if weight[d] == maximum}
        for x in moves:
            new = hits[x] - touched
            assert prolonger or not new or new == {x}
            charge = 0 if prolonger else sum(weight[d] for d in new)
            play(chosen | {x}, live - removes[x], not prolonger, s + charge)

    for first in (False, True):
        play(frozenset(), board, first, 0)
    count = play.cache_info().currsize
    play.cache_clear()
    return count


def check_recursion(limit):
    f = {}
    for n in range(1, limit + 1):
        depth = [0] * (n + 1)
        roots = []
        for d in tags(n):
            if not depth[d]:
                roots.append(d)
            for x in range(d, n + 1, d):
                depth[x] += 1
        f[n] = sum(LAMBDA ** (-h) for h in depth[1:])
        assert f[n] == depth[1:].count(0) + sum(f[n // r] for r in roots) / LAMBDA


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("The checks require Python assertions; remove -O.")
    print("Both starts, n = 2,...,26; states:", sum(check_play(n) for n in range(2, 27)))
    check_recursion(1000)
    print("Weighted quotient recursion passed through n = 1000.")
