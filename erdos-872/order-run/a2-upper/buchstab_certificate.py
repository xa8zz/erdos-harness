"""Integer enclosures for the Mellin criterion in round-01-exponent.md."""

from argparse import ArgumentParser
from array import array
from fractions import Fraction
from math import factorial


SCALE = 10**16


def ceildiv(a, b):
    return -((-a) // b)


def rational_box(x):
    return x.numerator // x.denominator, ceildiv(x.numerator, x.denominator)


def exp_box(x):
    t = Fraction(1)
    total = t
    for j in range(1, 97):
        t *= x / j
        total += t
    assert 0 < x < 97
    return total, total + (t * x / 97) / (1 - x / 98)


def euler_box():
    n = 10**6
    lo = sum(SCALE // j for j in range(1, n + 1))
    hi = lo + n
    elo = exp_box(Fraction(lo, SCALE) - Fraction(1, n))[0]
    ehi = exp_box(Fraction(hi, SCALE))[1]
    return rational_box(n * SCALE / ehi)[0], rational_box(n * SCALE / elo)[1]


def power_two_box(c):
    num, den = c.numerator, c.denominator
    lo, hi = 0, SCALE
    rhs = SCALE**den
    while hi > lo + 1:
        m = (lo + hi) // 2
        if (m**den << (den - num)) <= rhs:
            lo = m
        else:
            hi = m
    return lo, hi


def omega_cells(m, end):
    count = (end - 1) * m
    g_lo = array("Q", [SCALE]) * (count + 1)
    g_hi = array("Q", [SCALE]) * (count + 1)
    for j in range(m + 1, count + 1):
        g_lo[j] = g_lo[j - 1] + g_lo[j - m - 1] // j
        g_hi[j] = g_hi[j - 1] + ceildiv(g_hi[j - m], j - 1)
    return g_lo, g_hi


def interval(c, m, end, g, h):
    g_lo, g_hi = g
    h_lo, h_hi = h
    den, num = c.denominator, c.numerator
    a = den - num
    w_lo = w_hi = SCALE
    i_lo = i_hi = 0
    for j in range((end - 1) * m):
        d = 2 * m + j
        gap_lo = (g_lo[j] * m) // (m + j + 1) - h_hi
        gap_hi = ceildiv(g_hi[j + 1] * m, m + j) - h_lo
        next_lo = w_lo * (den * d - a) // (den * d)
        next_hi = ceildiv(w_hi * ((den * d - a) * d + den), den * d * d)
        i_lo += gap_lo * (next_lo if gap_lo >= 0 else w_hi)
        i_hi += gap_hi * (w_hi if gap_hi >= 0 else next_lo)
        w_lo, w_hi = next_lo, next_hi
    tail = Fraction(end + 2, (end + 1) * factorial(end + 1))
    scale = m * SCALE**2
    i_lo = Fraction(i_lo, scale) - tail
    i_hi = Fraction(i_hi, scale) + tail
    v_lo = i_lo - Fraction(2 * h_hi, SCALE) / c
    v_hi = i_hi - Fraction(2 * h_lo, SCALE) / c
    two_lo, two_hi = power_two_box(c)
    products = [v * Fraction(k, SCALE) for v in (v_lo, v_hi) for k in (two_lo, two_hi)]
    return min(products), max(products)


if __name__ == "__main__":
    args = ArgumentParser()
    args.add_argument("--mesh", type=int, default=120000)
    args.add_argument("--end", type=int, default=9)
    args.add_argument("exponents", nargs="*", default=["0.3434", "0.3435"])
    opts = args.parse_args()
    g = omega_cells(opts.mesh, opts.end)
    h = euler_box()
    print("e^-gamma enclosed:", tuple(v / SCALE for v in h))
    for val in opts.exponents:
        c = Fraction(val)
        lo, hi = interval(c, opts.mesh, opts.end, g, h)
        print(val, "B(c) in", (float(lo), float(hi)), "certified sign of B(c)+2:",
              "-" if hi < -2 else "+" if lo > -2 else "?")
