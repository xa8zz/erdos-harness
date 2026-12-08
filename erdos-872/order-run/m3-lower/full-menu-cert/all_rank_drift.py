"""Replay both all-rank, c <= .61 entropy integrals with integer upper bounds."""

from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call, run
from sys import argv
from tempfile import TemporaryDirectory


Q = 10 ** 12


def ceil(x):
    return -(-x.numerator // x.denominator)


def power_interval(x, p):
    if not x:
        return 0, 0
    a, b = p.numerator, p.denominator
    rhs, den = Q ** b * x.numerator ** a, x.denominator ** a
    lo, hi = 0, Q * ceil(max(x, F(1))) + 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m ** b * den <= rhs:
            lo = m
        else:
            hi = m
    return lo, lo + (lo ** b * den != rhs)


def inputs(D, S, A):
    p = F(79, 100)
    gamma, a = (F(3, 5), F(33, 25)) if A == 2 else (F(1), F(194, 125))
    assert a ** 5 >= A ** 2
    out = [D, S, A, ceil(a * Q)]
    out.extend(power_interval(F(k, k + 1), gamma)[1] for k in range(1, 4097))
    pu = [power_interval(F(i, D), p) for i in range(D + 1)]
    for i in range(D):
        den = power_interval(1 + F(i, D), p)[0]
        out.append(ceil(Q * a * F(pu[i + 1][1] - pu[i][0], den) / p))
    for i in range(D, (S + 1) * D):
        t = F(i, D)
        upper = power_interval(t / (1 + t), p)[1]
        out.append(ceil(a * upper / (D * t)))
    return " ".join(map(str, out))


if __name__ == "__main__":
    D = int(argv[1]) if len(argv) > 1 else 128
    S = int(argv[2]) if len(argv) > 2 else 20
    assert 1 <= D <= 256 and 10 <= S <= 30
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / "verify")
        src = str(Path(__file__).with_name("all_rank_drift.cpp"))
        check_call(["g++", "-std=c++20", "-Wall", "-Wextra", "-Werror", "-O3", src, "-o", exe])
        for a in (2, 3):
            run([exe], input=inputs(D, S, a), text=True, check=True)
