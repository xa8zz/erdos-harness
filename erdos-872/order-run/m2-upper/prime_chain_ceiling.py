"""Prime-only path obstruction at .63 to the explicit all-range coupon strategy."""

from fractions import Fraction as F
from functools import cache
from target_renewal import ceil_fraction, ceil_power


SCALE = 10**9


@cache
def log_plus(k):
    x = F(1,k)
    return sum((-1)**(j+1)*x**j/j for j in range(1, 8))


@cache
def lp(k):
    return ceil_fraction(SCALE*log_plus(k))


@cache
def ar(k):
    return ceil_fraction(SCALE*(k+1)*log_plus(k))


def upmul(x, y):
    return (x*y+SCALE-1)//SCALE


def exp_lower(x):
    value = term = F(1)
    for j in range(1, 16):
        term *= -x/j
        value += term
    return max(F(), value)


def certificate(n=500, m=128):
    vals = [ceil_power(F(j, 2*n), 37, 100, SCALE) for j in range(n+1)]
    total = F()
    den = 4*n*m
    for j in range(1,n+1):
        worst = 0
        for h in range(m):
            an, rn = j*(2*m-h), j*(h+1)
            a, r = (SCALE*an+den-1)//den, (SCALE*rn+den-1)//den
            r2, r3 = upmul(r, r), upmul(upmul(r,r), r)
            pure = (4*r2+2)//3+(r3+1)//2
            cross = 4*r+(8*r2+2)//3+(5*r3+3)//4
            worst = max(worst, lp(den//an)+upmul(ar(den//rn), r)+pure+upmul(a, cross))
        mass = (vals[j]-F(1,SCALE)-vals[j-1])*F(100,37)
        lower = mass*exp_lower(F(worst,SCALE))/(1-F(j-1,2*n))
        total += F((lower*SCALE).__floor__(), SCALE)
    assert total > 2
    return total


if __name__ == "__main__":
    value = certificate()
    print(f"c=.63, explicit below-sqrt maximum offers, prime-only path mass >= {value} = {float(value):.9f} > 2")
