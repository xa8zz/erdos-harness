"""Certify floor(n/log(n)^2) with exact rational bounds on log(n)."""

import argparse
from fractions import Fraction
from functools import cache


@cache
def log_bracket(t, terms):
    total = Fraction(0)
    step, power = t * t, t
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= step
    tail_bound = power / ((2 * terms + 1) * (1 - step))
    return 2 * total, 2 * (total + tail_bound)


def floor_cut(n):
    if n < 2:
        raise ValueError("n must be at least 2")
    k = n.bit_length() - 1
    power_of_two = 1 << k
    t = Fraction(n - power_of_two, n + power_of_two)
    terms = 8
    while True:
        low2, high2 = log_bracket(Fraction(1, 3), terms)
        low, high = log_bracket(t, terms)
        lower, upper = k * low2 + low, k * high2 + high
        a, b = n // (upper * upper), n // (lower * lower)
        if a == b:
            return a
        terms *= 2


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("first", type=int)
    p.add_argument("last", type=int, nargs="?")
    p.add_argument("--step", type=int, default=1)
    args = p.parse_args()
    for n in range(args.first, (args.last or args.first) + 1, args.step):
        print(n, floor_cut(n))
