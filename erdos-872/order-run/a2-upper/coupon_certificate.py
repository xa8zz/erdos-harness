"""Certify the bias-stratified block multiplier, using decimal ln/exp enclosures."""

from argparse import ArgumentParser
from decimal import Decimal, localcontext
from fractions import Fraction as F

from buchstab_certificate import SCALE, euler_box, interval, omega_cells, power_two_box, prime_moment, rational_box


def unary(x, name, upper):
    if name == "ln" and x == 1:
        return F(0)
    if name == "exp" and x == 0:
        return F(1)
    with localcontext() as ctx:
        ctx.prec = 36
        t = Decimal(x.numerator) / Decimal(x.denominator)
        t = t.next_plus() if upper else t.next_minus()
        f = getattr(t, name)()
        return F(f.next_plus() if upper else f.next_minus())


class Box:
    def __init__(self, a, b=None):
        self.a, self.b = F(a), F(a if b is None else b)
        assert self.a <= self.b

    def __add__(self, v):
        v = box(v)
        return Box(self.a + v.a, self.b + v.b)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.b, -self.a)

    def __sub__(self, v):
        return self + -box(v)

    def __rsub__(self, v):
        return box(v) + -self

    def __mul__(self, v):
        v = box(v)
        t = (self.a * v.a, self.b * v.a, self.a * v.b, self.b * v.b)
        return Box(min(t), max(t))

    __rmul__ = __mul__

    def inv(self):
        assert self.a * self.b > 0
        return Box(1 / self.b, 1 / self.a)

    def __truediv__(self, v):
        return self * box(v).inv()

    def __rtruediv__(self, v):
        return box(v) * self.inv()

    def log(self):
        assert self.a > 0
        return Box(unary(self.a, "ln", False), unary(self.b, "ln", True))

    def exp(self):
        return Box(unary(self.a, "exp", False), unary(self.b, "exp", True))

    def power(self, c):
        return (self.log() * c).exp()

    def print_box(self):
        return float(self.a), float(self.b)


def box(x):
    return x if isinstance(x, Box) else Box(x)


class Accumulator:
    def __init__(self):
        self.a = self.b = 0

    def add(self, v):
        self.a += rational_box(v.a * SCALE)[0]
        self.b += rational_box(v.b * SCALE)[1]

    def value(self):
        return Box(F(self.a, SCALE), F(self.b, SCALE))


def integral_corrections(c, m):
    den = 12 * m
    step = F(1, den)
    base = F(27, 64)
    lg = box(F(3, 4)).log()
    j1, j2 = Accumulator(), Accumulator()
    for i in range(4 * m, 6 * m):
        a = Box(F(i, den), F(i + 1, den))
        h = F(2, 3) * (3 * (1 - a) * lg).exp()
        j1.add(step * (h - base) * (1 - a).power(-c) / a)
    near_zero = 12 * box(step).power(2 - c) / (2 - c)
    j2.add(Box(-near_zero.b, near_zero.b))
    for i in range(1, 4 * m):
        u = Box(F(i, den), F(i + 1, den))
        rh = 1 / (1 - 2 * u) if i < 3 * m else (1 - 2 * u) / u
        lh = rh.log()
        lgap = lh if i < 2 * m else (2 - 3 * u).log()
        bracket = (1 / (2 * (1 + u)) - base) * lh - lgap / (18 * (1 + u))
        j2.add(step * u.power(-c) * bracket / (1 - u))
    return j1.value(), j2.value()


def tilted_prime(c):
    k = 64
    total = sum(F(1, 4**j) / (2 * j + 1 - c) for j in range(k))
    tail = F(4, 3 * 4**k) / (2 * k + 1 - c)
    a, b = power_two_box(c)
    return Box(F(a, SCALE) * total, F(b, SCALE) * (total + tail))


def certify(c, m, g, h, omega_mesh):
    bb = Box(*interval(c, omega_mesh, 9, g, h))
    assert bb.b < -1
    moment = Box(bb.a / (1 + bb.a), bb.b / (1 + bb.b))
    prime = Box(*prime_moment(c))
    j1, j2 = integral_corrections(c, m)
    gamma = tilted_prime(c) + (F(27, 64) + j1) * (moment - prime) + j2
    print("c =", c, "M", moment.print_box(), "I", prime.print_box())
    print("J1", j1.print_box(), "J2", j2.print_box())
    print("multiplier", gamma.print_box(), "strictly below 2:", gamma.b < 2)
    return gamma


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("c", nargs="*", default=["0.501"])
    parser.add_argument("--mesh", type=int, default=500)
    parser.add_argument("--omega-mesh", type=int, default=100000)
    args = parser.parse_args()
    g, h = omega_cells(args.omega_mesh, 9), euler_box()
    for c in args.c:
        certify(F(c), args.mesh, g, h, args.omega_mesh)
