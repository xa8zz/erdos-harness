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
        numerator = (den * d - a) * 2 * den * d + a * (a + den)
        next_hi = ceildiv(w_hi * numerator, 2 * den * den * d * d)
        i_lo += gap_lo * (next_lo if gap_lo >= 0 else w_hi)
        i_hi += gap_hi * (w_hi if gap_hi >= 0 else next_lo)
        w_lo, w_hi = next_lo, next_hi
    tail = Fraction(end + 2, (end + 1) * factorial(end + 1))
    scale = m * SCALE**2
    i_lo = Fraction(i_lo, scale) - tail
    i_hi = Fraction(i_hi, scale) + tail
    constant = [Fraction(2 * hh, SCALE) / c for hh in (h_lo, h_hi)]
    v_lo = i_lo - max(constant)
    v_hi = i_hi - min(constant)
    two_lo, two_hi = power_two_box(c)
    products = [v * Fraction(k, SCALE) for v in (v_lo, v_hi) for k in (two_lo, two_hi)]
    return min(products), max(products)


def prime_moment(c):
    k = 80
    a, b = power_two_box(c)
    total = sum(Fraction(1, 2**j) / (j + 1 - c) for j in range(k))
    rest = Fraction(2, 2**k) / (k + 1 - c)
    return Fraction(a, SCALE) * total, Fraction(b, SCALE) * (total + rest)


def prime_phase(c, m, end, g, h):
    summaries = []
    for j in range(3):
        s = c - 2 * j
        a, b = interval(s, m, end, g, h)
        assert b < -1 or a > -1
        moment = a / (1 + a), b / (1 + b)
        prime = prime_moment(s)
        summaries.append((moment, prime))
        print(str(s), "total", tuple(float(v) for v in moment), "prime", tuple(float(v) for v in prime))
    (m0, p0), (m2, p2), (m4, p4) = summaries
    bound = (m0[1] + p0[1]) / 2 + (m2[1] - p2[0]) / 2 + Fraction(9, 16) * (m4[1] - p4[0])
    print("prime-phase coefficient before half-draft <=", float(bound), "strict contraction:", bound < 2)
    return bound


if __name__ == "__main__":
    args = ArgumentParser()
    args.add_argument("--mesh", type=int, default=120000)
    args.add_argument("--end", type=int, default=9)
    args.add_argument("--prime-phase", action="store_true")
    args.add_argument("exponents", nargs="*", default=["0.3434", "0.3435"])
    opts = args.parse_args()
    g = omega_cells(opts.mesh, opts.end)
    h = euler_box()
    print("e^-gamma enclosed:", tuple(v / SCALE for v in h))
    for val in opts.exponents:
        c = Fraction(val)
        if opts.prime_phase:
            prime_phase(c, opts.mesh, opts.end, g, h)
            continue
        lo, hi = interval(c, opts.mesh, opts.end, g, h)
        print(val, "B(c) in", (float(lo), float(hi)), "certified sign of B(c)+2:",
              "-" if hi < -2 else "+" if lo > -2 else "?")
