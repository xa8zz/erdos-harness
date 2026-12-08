"""Condition terminal coupon prices on the next root; certify a matrix contraction."""

from argparse import ArgumentParser
from fractions import Fraction as F

from buchstab_certificate import euler_box, interval, omega_cells, prime_moment
from coupon_certificate import Box, certify, tilted_prime
from pair_coupon_certificate import Q, exp_upper, fixed, lower_cap_table, savings, up


def child_prices(grid, classes, c):
    nb = len(classes)
    upper = [[Q] * nb for _ in range(grid + 1)]
    eta = [0] + [fixed(j * Box(1 + F(1, j)).log())[0] for j in range(1, 2 * grid + 1)]
    ep = [exp_upper(i) for i in range(10001)]
    for i in range(grid + 1):
        u = F(i, grid)
        uh = F(i + 1, grid)
        if u >= 1:
            break
        basic = up(grid * Q, grid + i)
        cv = min(basic, ep[10000 * eta[int(2 / uh)] * i // (Q * grid)])
        upper[i][0] = up(cv * ep[8900 * i * i // grid**2], Q)
        for j, (v, w) in enumerate(classes[1:], 1):
            t = u * (1 - w)
            cap = int(1 / t) if t else None
            first = F(cap, 1 + cap) if cap else F(1)
            f = first / ((1 + u * v) * (1 + 4 * u * u * v * (1 - v)))
            upper[i][j] = min(basic, up(Q * f.numerator, f.denominator))
    return upper


def matrix(c, grid, bins, comp):
    assert grid % (2 * bins) == 0
    classes = [None] + [(F(i, 2 * bins), F(i + 1, 2 * bins)) for i in range(bins)]
    hp = child_prices(grid, classes, c)
    matrix = [[0] * len(classes) for _ in classes]
    power = [(0, 0)] + [fixed(Box(F(i, grid)).power(1-c)) for i in range(1, grid + 1)]
    for i in range(grid // 2):
        row = 1 + (2 * bins * i // grid)
        mass = F(power[i+1][1] - power[i][0], Q) / ((1-c) * (1-F(i+1, grid)))
        for j in range(len(classes)):
            matrix[row][j] += up(mass.numerator * hp[i][j], mass.denominator)
    delta = [0] * len(classes)
    powlo = [0] + [fixed(Box(F(i, grid)).power(-c))[0] for i in range(1, grid + 1)]
    for i in range(grid // 3, grid // 2):
        for j in range(grid // 4, i):
            if i + 2 * j <= grid or i + j + 2 >= grid:
                continue
            R = grid - i - j
            r = R - 2
            if r < 0:
                continue
            base = grid * Q // (grid + R)
            a = grid // (i + 1)
            b = grid // (j + 1)
            for z, vv in enumerate(classes):
                l = F(1) if vv is None else vv[0]
                num = grid * grid * l.denominator
                den = num + 4*j*r*l.numerator
                hi = up(hp[r][z] * num, den)
                if z and 2 * ((j+1) * vv[0].denominator + R * (vv[0].denominator-vv[0].numerator)) < grid * vv[0].denominator:
                    t = 1 - vv[1]
                    num = grid * grid * t.denominator
                    hi = up(hi * num, num + 4*j*r*t.numerator)
                if z and 2 * ((i+1) * vv[1].denominator + R * vv[1].numerator) < grid * vv[1].denominator:
                    num = grid * grid * vv[0].denominator
                    hi = up(hi * num, num + 4*i*r*vv[0].numerator)
                if z and 2 * ((i+1) * vv[0].denominator + R * (vv[0].denominator-vv[0].numerator)) < grid * vv[0].denominator:
                    t = 1 - vv[1]
                    num = grid * grid * t.denominator
                    hi = up(hi * num, num + 4*i*r*t.numerator)
                saving = max(0, base - hi) * a * b // ((1+a)*(1+b))
                delta[z] += saving * powlo[R] // (Q * (i+1) * (j+1))
    c_upper = up(comp.numerator * Q, comp.denominator)
    matrix[0] = [c_upper - d for d in delta]
    assert all(x >= 0 for row in matrix for x in row)
    return matrix, delta


def ratio(B):
    guess = [1.] * len(B)
    for _ in range(30):
        v = [sum(x*y/Q for x, y in zip(row, guess)) for row in B]
        guess = [x/max(v) for x in v]
    v = [max(1, round(x*Q)) for x in guess]
    bounds = [F(sum(b*x for b,x in zip(row, v)), Q*a) for row,a in zip(B,v)]
    return max(bounds), v


if __name__ == "__main__":
    args = ArgumentParser()
    args.add_argument("c", type=F, nargs="?", default=F(27, 50))
    args.add_argument("--prefix-grid", type=int, default=480)
    args.add_argument("--cap-grid", type=int, default=4500)
    args.add_argument("--grid", type=int, default=720)
    args.add_argument("--bins", type=int, default=12)
    args.add_argument("--rich-prefix", action="store_true")
    opts = args.parse_args()
    c, mesh = opts.c, 100000
    g, h = omega_cells(mesh, 9), euler_box()
    old = certify(c, 500, g, h, mesh)
    b = Box(*interval(c, mesh, 9, g, h))
    moment = Box(b.a / (1+b.a), b.b/(1+b.b))
    caps = lower_cap_table(c, opts.cap_grid, moment, Box(*prime_moment(c)))
    gain = savings(c, opts.prefix_grid, caps, True, opts.rich_prefix)
    comp = old.b - gain - tilted_prime(c).a
    B, delta = matrix(c, opts.grid, opts.bins, comp)
    r, v = ratio(B)
    print("unconditioned composite mass upper", float(comp), "type-conditioned savings lower", [d/Q for d in delta])
    print("positive integer witness", v)
    print("maximum ratio upper", float(r), "strictly below 2:", r<2)
