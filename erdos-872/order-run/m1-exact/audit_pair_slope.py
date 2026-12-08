"""Check the length-normalized pair-drop criterion on every small residual."""

from fractions import Fraction
from functools import lru_cache
from math import log


def check(n):
    board = tuple(range(2, n + 1))
    kill = [sum(1 << j for j, y in enumerate(board) if not (x % y and y % x)) for x in board]

    def moves(s):
        return [s & ~g for j, g in enumerate(kill) if (s >> j) & 1]

    @lru_cache(None)
    def value(s):
        if not s:
            return 0, 0
        c = [value(t) for t in moves(s)]
        return 1 + max(b for _, b in c), 1 + min(a for a, _ in c)

    @lru_cache(None)
    def audit(s):
        if not s:
            return
        v = value(s)[0]
        h = min(max(Fraction(v - value(u)[0], 2) for u in moves(t)) if t else Fraction(v)
                for t in moves(s))
        assert h == 1, (s, v, h)
        for t in moves(s):
            audit(t)

    @lru_cache(None)
    def entropy(s, depth, p_next):
        if not s:
            return log(Fraction(n - 1, depth))
        cs = [entropy(x, depth + 1, not p_next) for x in moves(s)]
        return (min if p_next else max)(cs)

    s = (1 << len(board)) - 1
    audit(s)
    a, b = value(s)
    assert entropy(s, 0, True) == log(Fraction(n - 1, a))
    assert entropy(s, 0, False) == log(Fraction(n - 1, b))
    return audit.cache_info().currsize


if __name__ == "__main__":
    counts = [check(n) for n in range(2, 23)]
    print("both entropy starters exact, all pair-slopes = 1:", sum(counts), "distinct (n,state) through 22")
