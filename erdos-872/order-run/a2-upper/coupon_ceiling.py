"""Lower moment certificates for obstructions of the specified pricing methods."""

from fractions import Fraction as F
from math import comb, factorial

from buchstab_certificate import SCALE, euler_box, interval, omega_cells, power_two_box, prime_moment
from coupon_certificate import Box


def prime_barrier(c, g, h):
    aa = 3 * Box(F(3, 2)).log()
    b = Box(*interval(c, 100000, 9, g, h))
    m = Box(b.a / (1+b.a), b.b / (1+b.b))
    p = [Box(*prime_moment(c-j)) for j in range(4)]
    poly = p[0] - aa*p[1] + aa*aa*p[2]/2 - aa*aa*aa*p[3]/6
    return F(8, 27) * (m - p[0]) + poly


def majority_barrier(c):
    aa = 3 * Box(F(3, 2)).log()
    coeff = Box(1)
    value = Box(0)
    for j in range(11):
        if j:
            coeff = coeff*(4-aa)/j
        integral = sum(F((-1)**i*comb(3,i), 2**(j+i))/(j+i+1-c) for i in range(4))
        assert integral > 0
        value += coeff * integral
    a, b = power_two_box(c)
    return value * Box(F(a,SCALE), F(b,SCALE))


if __name__ == "__main__":
    g, h = omega_cells(100000, 9), euler_box()
    c1, c2 = F(271, 500), F(129, 200)
    for name, c, r in [("prime-only", c1, prime_barrier(c1,g,h)),
                       ("majority divisors", c2, majority_barrier(c2))]:
        print(name, "c =", str(c), "lower integral certified >=", float(r.a), "exceeds 2:", r.a > 2)
