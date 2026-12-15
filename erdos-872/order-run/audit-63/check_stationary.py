"""Verify stationary error, log gain and slope from either replay.sh output grid."""

from decimal import ROUND_CEILING, ROUND_FLOOR, localcontext
from decimal import Decimal as D
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path
from sys import argv

work = Path(argv[1])
cost = work / "result.cost"
checks = Path(__file__).resolve().parents[1] / "m1-exact/lower_quad_certificate/checks"
grids = {
    "quad": (94941418874, ".60170325"),
    "quad-hi": (97339641076, ".601696"),
}
for row in (checks / "quad.inputs").read_text().splitlines():
    digest, name = row.split()
    assert sha256((work / name).read_bytes()).hexdigest() == digest
gain_min, target = {
    (checks / f"{name}.cost").read_text().split()[0]: values
    for name, values in grids.items()
}[sha256(cost.read_bytes()).hexdigest()]
M, Q, L, SW = 10**16, 10**9, 10**26, 10**32


def ceil_div(a, b):
    return -(-a // b)


def log_series(n, d):
    a, b = n - d, n + d
    assert 0 <= 3 * a <= b
    z = 0
    p, q = a, b
    for i in range(1, 52, 2):
        z += (2 * L * p) // (i * q)
        p, q = p * a * a, q * b * b
    assert 2 * L * 9 < (8 * 53) * (3**53)
    return z, z + 27


ln2 = log_series(2, 1)


@cache
def poslog(n):
    k = n.bit_length() - 1
    l, u = log_series(n, 1 << k)
    return l + k * ln2[0], u + k * ln2[1]


with (work / "policy").open() as f:
    assert list(map(int, next(f).split())) == [64, 0, 128, 32, 4, 4, 8, 2, 2, 8, 2]
    P = [list(map(int, r.split())) for r in f]
with cost.open() as f:
    mass = list(map(int, next(f).split()))
    C = [list(map(int, r.split())) for r in f]
bonus = list(map(int, (work / "bonus").read_text().split()))
assert len(P) == 512 and len(C) == 8 and len(mass) == len(bonus) == 304


def class_to_bin(k):
    if k < 128:
        return 256 + 4 * (k // 2)
    if k < 256:
        return 8 * ((k - 128) // 4)
    if k < 288:
        return 32 * ((k - 256) // 4)
    return 32 * ((k - 288) // 2)


with (work / "fine").open() as f:
    n = int(next(f))
    counts = [0] * 304
    Lsum = [0] * 304
    mpr = 0
    for i, row in enumerate(f, 1):
        j, lo, hi, *_, m = map(int, row.split())
        assert 0 < m and 0 <= lo < hi <= Q // 2
        counts[j] += m
        if j < 128:
            den = 2 * 4096**3
            assert (
                j == mpr // 32
                and lo == Q * mpr**3 // den
                and hi == ceil_div(Q * (mpr + 1) ** 3, den)
            )
            v = poslog(den)[1] - (
                3 * poslog(mpr)[0] if mpr else -ceil_div(500 * L, 199)
            )
            mpr += 1
        elif lo:
            v = poslog(Q)[1] - poslog(lo)[0]
        else:
            v = poslog(10**64)[1]
        Lsum[j] += v * m
    assert i == n and mpr == 4096 and counts == mass

edges = []
gain = []
slope = []
amp = F(0)
for s, p in enumerate(P):
    tot = sum(p)
    assert len(p) == 304 and min(p) >= 0 and tot > 0
    lag = (s % 256) // 64
    rowhead = 4 * (s // 256) + lag
    A, B, e = 0, 0, {}
    for j, w in enumerate(p):
        if not w:
            continue
        q = class_to_bin(j) + lag
        e[q] = e.get(q, 0) + w
        g = poslog(mass[j] * tot)[0] - poslog(M * w)[1] - ln2[1]
        g += bonus[j] * (L // 10**14) - C[rowhead][j] * (L // Q)
        A += w * g
        B += w * ceil_div(Lsum[j], mass[j])
        amp = max(amp, F(M * w, mass[j] * tot))
    edges.append((tot, e))
    gain.append(A // tot)
    slope.append(ceil_div(B, tot))

delta = min(F(p[0], sum(p)) for p in P) ** 2
assert delta > 0
x = [0] * 512
x[256] = SW
for i in range(140):
    y = [0] * 512
    for (tot, e), a in zip(edges, x):
        for q, w in e.items():
            y[q] += a * w // tot
    y[256] += SW - sum(y)
    x = y

v = [F(-a, SW) for a in x]
for (tot, e), a in zip(edges, x):
    for q, w in e.items():
        if a:
            v[q] += F(a * w, SW * tot)
error = 2 * sum(map(abs, v)) / delta

lo = F(sum(a * g for a, g in zip(x, gain)), SW * L) - error * F(max(map(abs, gain)), L)
tail = (
    amp
    * F(4, 10**16)
    * sum(2 ** (s * s) for s in range(1, 5))
    / (1 - F(".602") - F(1, 4))
)
hi = F(sum(a * g for a, g in zip(x, slope)), SW * L) + error * F(max(slope), L) + tail
assert lo >= F(gain_min, 10**14) and hi <= F(319937273165581, 10**14)
surplus = lo - (F(".602") - F(target)) * hi
assert surplus > 0
with localcontext() as ctx:
    ctx.prec = 18

    def pd(x):
        return D(x.numerator) / D(x.denominator)

    ctx.rounding = ROUND_CEILING
    print("Independent stationary residual rigorous L1 error <=", pd(error))
    print(
        "Independent gain floor, slope ceiling (units 1e-14):",
        int(lo * 10**14),
        ceil_div(hi.numerator * 10**14, hi.denominator),
    )
    ctx.rounding = ROUND_FLOOR
    print(f"Independent log surplus at {target} >=", pd(surplus))
