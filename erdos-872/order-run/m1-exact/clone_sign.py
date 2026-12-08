"""Directed rational cell masses for the .61 upper pressure sign."""

from fractions import Fraction as F
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys


def power_floor(x, num, den, scale):
    lhs = x.numerator**num * scale**den
    rhs = x.denominator**num
    lo, hi = 0, scale + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**den * rhs <= lhs:
            lo = mid
        else:
            hi = mid
    return lo


def masses(n):
    prec = 1 << 48
    scale = 10**12
    p = [power_floor(F(i, 2 * n), 39, 100, prec) for i in range(n + 1)]
    ret = []
    for i in range(n):
        v = F(100 * (p[i+1] + 1 - p[i]), 39 * prec) / (1 - F(i+1, 2*n))
        ret.append(-(-v.numerator * scale // v.denominator))
    return ret


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    l = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    assert n >= 2 and l >= 2 and n % l == 0
    with TemporaryDirectory() as td:
        exe = Path(td) / "clone-sign"
        run(["g++", "-O3", "-std=c++20", "-Wall", "-Wextra", "-Werror",
             str(Path(__file__).with_suffix(".cpp")), "-o", str(exe)], check=True)
        run([str(exe), str(n), str(l)], input="\n".join(map(str, masses(n))),
            text=True, check=True)
