"""Directed contraction obstruction for the prime-and-dimer ideal clone sublaw."""

import argparse
from fractions import Fraction as F
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from target_renewal import ceil_fraction, ceil_power


Q = 10_000_000_000


def rational_power_hi(x, p):
    return ceil_power(x, p.numerator, p.denominator, Q * Q)


def tail_coefficients():
    a = [F(1), F(1)]
    for k in range(2, 14):
        a.append((a[-1] + a[-2] / 4) / (2**k - 1))
    ck = [k**k * a[k] for k in range(1, 14)]
    ck[-1] = 2 * (ck[-2] + ck[-1])
    return [ceil_fraction(Q*x) for x in ck]


def kernel(c, g, m, p, q, exe):
    data = [g, m, p, q, *tail_coefficients()]
    power = 1-c
    for cap in (2, 3):
        w = g * m
        pts = [Q * j**3 // (cap * w**3) for j in range(w + 1)]
        high = [rational_power_hi(F(x, Q), power) for x in pts]
        for i in range(w):
            inc = max(F(0), high[i+1] - F(1, Q*Q) - high[i]) / power
            data.extend((pts[i], pts[i+1], (Q*inc).__floor__()))
    run = subprocess.run([exe], input=" ".join(map(str, data)), text=True, check=True,
                         capture_output=True)
    return [list(map(int, row.split())) for row in run.stdout.splitlines()]


def ratio(M):
    f = [Q]*len(M)
    for _ in range(22):
        y = [sum(a*b for a, b in zip(row, f)) for row in M]
        f = [v*Q//max(y) for v in y]
    z = [sum(a*b for a, b in zip(row, f)) for row in M]
    return min(F(v, Q*y) for v, y in zip(z, f) if y), sum(v > 0 for v in f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("c", type=F, nargs="?", default=F(".61"))
    ap.add_argument("--grid", type=int, default=64)
    ap.add_argument("--micro", type=int, default=3)
    ap.add_argument("--parent", type=int, default=6)
    ap.add_argument("--child", type=int, default=3)
    ap.add_argument("--exe")
    ap.add_argument("--require", action="store_true")
    args = ap.parse_args()
    with TemporaryDirectory() as td:
        exe = args.exe or str(Path(td)/"dimer_kernel")
        if not args.exe:
            subprocess.run(["g++", "-O3", "-std=c++20", str(Path(__file__).with_suffix(".cpp")),
                            "-o", exe], check=True)
        M = kernel(args.c, args.grid, args.micro, args.parent, args.child, exe)
        result, positive = ratio(M)
    print("positive entries of witness:", positive, "of", len(M))
    print("minimum lower-kernel ratio:", result, f"= {float(result):.10f}", "above two:", result > 2)
    if args.require:
        assert result > 2


if __name__ == "__main__":
    main()
