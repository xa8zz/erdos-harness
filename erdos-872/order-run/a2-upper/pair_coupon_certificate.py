"""Rigorous lower Darboux savings from pair coupons on three-prime prefixes."""

from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
from struct import pack
from subprocess import run
from tempfile import TemporaryDirectory

from buchstab_certificate import euler_box, interval, omega_cells, prime_moment
from coupon_certificate import Box, certify


Q = 10**13


def up(a, b):
    return (a + b - 1) // b


def fixed(v):
    return v.a.numerator * Q // v.a.denominator, up(v.b.numerator * Q, v.b.denominator)


def exp_upper(x, den=10000):
    value = up(Q * 64 * den, 64 * den + x)
    for _ in range(6):
        value = up(value * value, Q)
    return value


def lower_cap_table(c, n, moment, prime):
    pow2 = [(0, 0)] + [fixed(Box(F(j, n)).power(-c)) for j in range(1, n + 1)]
    lo, hi = [0] * (n + 1), [0] * (n + 1)
    lo[n // 2], hi[n // 2] = fixed(moment - prime)
    for j in range(n // 2, n - 1):
        lo[j + 1] = lo[j] + pow2[n - j][0] // (j + 1)
        hi[j + 1] = hi[j] + up(pow2[n - j - 1][1], j)
    lo[n], hi[n] = fixed(moment)
    for j in range(n // 2 - 1, 0, -1):
        x = n * j // (n - j)
        y = up(n * (j + 1), n - j - 1)
        if x <= j:
            break
        lo[j] = max(0, lo[j + 1] - up(hi[y] * pow2[n - j - 1][1], j * Q))
        hi[j] = hi[j + 1] - lo[x] * pow2[n - j][0] // ((j + 1) * Q)
        assert 0 <= lo[j] <= hi[j]
    return lo


def savings(c, m, caps, dominant, rich=False):
    n = len(caps) - 1
    half = m // 2
    powlo = [0] + [fixed(Box(F(j, m)).power(-c))[0] for j in range(1, m + 1)]
    prime = [0] + [up((up(m, i) - 1) * Q, up(m, i)) for i in range(1, half + 1)]
    log34 = Box(F(3, 4)).log()
    base = [0] + [fixed(Box(F(27, 64)) if 3 * (i + 1) <= m else
                        (F(2, 3) * (3 * (1 - Box(F(i, m))) * log34).exp()) if 3 * i >= m else
                        Box(F(3, 8)))[0] for i in range(1, half + 1)]
    ep = [exp_upper(i) for i in range(22001)]
    eta = [0] + [fixed((m // (k + 1)) * Box(1 + F(1, m // (k + 1))).log())[0]
                 for k in range(1, half + 1)]
    pair = [up(m * m * Q, m * m + 4 * i) for i in range(m * m + 1)]
    if rich:
        with TemporaryDirectory() as temp:
            binary = Path(temp) / "prefix"
            run(["c++", "-std=c++20", "-O3", str(Path(__file__).with_name("rich_prefix.cpp")), "-o", str(binary)], check=True)
            data = bytearray()
            for arr in (caps, powlo, prime, base, ep, eta, pair):
                data.extend(pack(f"<{len(arr)+1}q", len(arr), *arr))
            result = run([str(binary), str(m)], input=data, capture_output=True, check=True)
            values = list(map(int, result.stdout.split()))
            print("native prefix lower savings (rank3, rank>=4)", [v/Q for v in values])
            return F(sum(values), Q)
    val = [0, 0]
    mass = [0, 0]
    boxes = [0, 0]
    for i in range(1, half):
        for j in range(1, min(i, (m - i - 1) // 2)):
            ij = up(prime[i] * prime[j], Q)
            if 2 * (i + j + 2) < m:
                ij = up(ij * pair[i * j], Q)
            for k in range(1, min(j, m - i - j - 2)):
                R, r = m - i - j - k, m - i - j - k - 3
                if r >= k + 1:
                    phase, cap, cdf = 1, k + 1, caps[min(n, n * k // R)]
                    tail = ep[10000 * eta[k] * r // (Q * m)]
                elif R <= k:
                    phase, cap, cdf = 0, R, Q
                    tail = Q
                else:
                    continue
                tail = min(tail, up(Q * m, m + r))
                h = up(up(ij * prime[k], Q) * tail, Q)
                for x in (i, j):
                    if 2 * (x + k + 2) < m:
                        h = up(h * pair[x * k], Q)
                for x in (i, j, k):
                    if 2 * (x + 1 + cap) < m:
                        h = up(h * pair[x * r], Q)
                if phase:
                    h = up(h * ep[17800 * r * max(0, r - cap) // (m * m)], Q)
                if dominant:
                    if i > j + k + 2 and 2 * (i + j + k + 3) < m:
                        h = up(h * m**3, m**3 + 8 * i * j * k)
                    for x, y in ((i, j), (i, k), (j, k)):
                        if x > y + 1 + cap and 2 * (x + y + 2 + cap) < m:
                            h = up(h * m**3, m**3 + 8 * x * y * r)
                    for x in (i, j, k):
                        if x > 2 * cap and 2 * (x + 1 + 2 * cap) < m:
                            sub = 38000 * x * r * max(0, r - cap) // m**3
                            h = up(h * ep[sub], Q)
                gain = max(0, base[i] - h)
                den = (i + 1) * (j + 1) * (k + 1)
                val[phase] += gain * cdf * powlo[R] // (den * Q**2)
                mass[phase] += cdf * powlo[R] // (den * Q)
                boxes[phase] += 1
    print("prefix boxes (rank 3, rank >=4)", boxes, "captured mass lower", [v / Q for v in mass])
    print("rigorous extra savings >=", [v / Q for v in val])
    return F(sum(val), Q)


if __name__ == "__main__":
    args = ArgumentParser()
    args.add_argument("c", type=F, nargs="?", default=F(21, 40))
    args.add_argument("--grid", type=int, default=240)
    args.add_argument("--cap-grid", type=int, default=3000)
    args.add_argument("--pairs-only", action="store_true")
    args.add_argument("--rich-prefix", action="store_true")
    opts = args.parse_args()
    h = euler_box()
    mesh = 100000
    g = omega_cells(mesh, 9)
    old = certify(opts.c, 500, g, h, mesh)
    b = Box(*interval(opts.c, mesh, 9, g, h))
    moment = Box(b.a / (1 + b.a), b.b / (1 + b.b))
    caps = lower_cap_table(opts.c, opts.cap_grid, moment, Box(*prime_moment(opts.c)))
    gain = savings(opts.c, opts.grid, caps, not opts.pairs_only, opts.rich_prefix)
    bound = old.b - gain
    print("improved multiplier <=", float(bound), "strictly below 2:", bound < 2)
