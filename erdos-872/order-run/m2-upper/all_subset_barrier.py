"""Rational prime-chain obstruction for label-symmetric, static support coupons."""

from fractions import Fraction as F
from math import prod


def tails(u, b, k):
    return ((k * u * (1-b)/(1-u))**k * b**(k*(k-1)//2)
            / prod(1-b**j for j in range(1, k+1)))


def tail_ratio_bound(u, b, k):
    return (3*(k+1)*u*(1-b)/(1-u))*b**k/(1-b**(k+1))


def logloss(u, b):
    stop = 8
    ratio = tail_ratio_bound(b, b, stop)
    assert ratio < F(1, 20) and b*(stop+2) < stop+1
    return 5*u/4 + sum(tails(u, b, k) for k in range(2, stop)) + tails(u, b, stop)/(1-ratio)


def exp_minus_lower(z):
    assert 0 <= z < 8
    term, partial = F(1), F(1)
    for k in range(1, 24):
        term = -term*z/k
        partial += term
    return max(F(0), partial)


def floor_grid(x, n):
    return F((x*n).__floor__(), n)


def certificate(cells=128):
    tmax = F(3, 4)
    b = tmax**3
    h = tmax/cells
    total = F(0)
    for i in range(cells):
        lo, hi = (i*h)**3, ((i+1)*h)**3
        loss = -floor_grid(-logloss(hi, b), 10**8)
        total += floor_grid(3*h*exp_minus_lower(loss)/(1-lo), 10**10)
    assert total > 2
    return total


if __name__ == "__main__":
    value = certificate()
    print(f"c = 2/3, b = 27/64, 128 rational cells; mass >= {value} = {float(value):.10f} > 2")
