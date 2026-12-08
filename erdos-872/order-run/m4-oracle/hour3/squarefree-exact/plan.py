"""Enumerate the prespecified cutoffs and certify floor(log(log(N)))."""

import argparse
from fractions import Fraction
from functools import cache
from math import isqrt


@cache
def log_series(t, terms):
    val, power, step = Fraction(0), t, t * t
    for j in range(terms):
        val += power / (2 * j + 1)
        power *= step
    return 2 * val, 2 * (val + power / ((2 * terms + 1) * (1 - step)))


def log_bounds(x, terms):
    x = Fraction(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    scale = Fraction(2) ** k
    r = x / scale
    if r < 1:
        k -= 1
        r *= 2
    low, high = log_series((r - 1) / (r + 1), terms)
    two_low, two_high = log_series(Fraction(1, 3), terms)
    a, b = sorted((k * two_low, k * two_high))
    return a + low, b + high


def primary_b(n):
    if n < 2:
        raise ValueError("N must be at least 2")
    for terms in (8, 16, 32, 64):
        lower, upper = log_bounds(n, terms)
        lo = log_bounds(lower, terms)[0] // 1
        hi = log_bounds(upper, terms)[1] // 1
        if lo == hi:
            return lo
    raise ArithmeticError(f"Unable to certify floor(log(log({n})))")


def primes_from(b, count):
    out = []
    n = max(2, b + 1)
    while len(out) < count:
        if not any(n % k == 0 for k in range(2, 1 + isqrt(n))):
            out.append(n)
        n += 1
    return out


def cases():
    primary = set(range(2, 251)) | set(range(255, 501, 5)) | {1618, 1619, 1620}
    groups = {
        "primary": {(n, primary_b(n)) for n in primary},
        "B0": {(n, 0) for n in [20, 30, 40, 60, 77, 78, 79, 80, 100, 150, 200, 250, 300, 350]},
        "B2-dense": {(n, 2) for n in range(2, 516)},
    }
    steps = {
        2: (65, 650, 30), 3: (150, 1250, 50), 5: (400, 2600, 100),
        7: (600, 4000, 200), 11: (1000, 6500, 250),
        17: (2000, 14500, 1000), 23: (2000, 38000, 2000),
    }
    for b, (start, stop, step) in steps.items():
        a, c, p, q = primes_from(b, 4)
        first3, overlap3, first4 = a * c * p, a * c * q, a * c * p * q
        ns = set(range(start, stop + 1, step))
        ns |= {v + offset for v in (a * c, first3, overlap3) for offset in (-1, 0, 1)}
        if first4 <= stop:
            ns |= {first4 - 1, first4, first4 + 1}
        groups[f"B{b}"] = {(n, b) for n in ns}
    groups["supplemental"] = {
        (400, 1), (410, 1), (420, 1), (425, 1), (435, 1), (450, 1), (470, 1),
        (680, 2), (720, 2), (760, 2), (800, 2), (850, 2),
        (1300, 3), (1350, 3), (1450, 3), (1500, 3), (1600, 3),
        (2700, 5), (2800, 5),
        (3300, 7), (3396, 7), (3500, 7), (3850, 7), (3900, 7), (4200, 7), (5434, 7),
        (4300, 11), (5100, 11), (6353, 11), (4199, 13), (5083, 13),
        (6000, 29), (7500, 29), (8000, 31), (9500, 31), (10000, 43), (12500, 43),
    }
    return groups


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("group", nargs="*", help="primary, B0, B2, B2-dense, B3, B5, B7, B11, B17, B23, supplemental")
    args = p.parse_args()
    all_cases = cases()
    rows = set().union(*(all_cases[g] for g in (args.group or all_cases)))
    for n, b in sorted(rows, key=lambda row: (row[1], row[0])):
        print(n, b)
