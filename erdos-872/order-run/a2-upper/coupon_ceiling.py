"""Lower moment certificates for obstructions of the specified pricing methods."""

from fractions import Fraction as F
from math import comb

from buchstab_certificate import SCALE, euler_box, interval, omega_cells, power_two_box, prime_moment
from coupon_certificate import Box
from pair_coupon_certificate import Q, fixed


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


def prime_piece(c, left, right, aa):
    res, coeff = Box(0), Box(1)
    for j in range(11):
        if j:
            coeff = coeff * (4-aa)/j
        part = Box(0)
        for i in range(4):
            e = j+i+1-c
            mass = Box(right).power(e) - (Box(left).power(e) if left else 0)
            part += (-1)**i * comb(3,i) * mass/e
        res += coeff * part
    return res


def three_rank(c, m):
    aa = 3*Box(F(3,2)).log()
    pp = Box(0)
    for l, r, k in [(0,F(1,8),8),(F(1,8),F(1,5),5),(F(1,5),F(1,3),3),(F(1,3),F(1,2),2)]:
        pp += prime_piece(c, F(l), r, (k+1)*Box(1+F(1,k)).log())
    w = [0] + [fixed(Box(F(i,m)).power(-c) * (-aa*F(i,m)).exp() * (1-F(i,m))**4)[0]
               for i in range(1,m+1)]
    lam = [Q*(m//(i+1))//(1+m//(i+1)) for i in range(m)]
    sem = tri = 0
    for i in range(1,m//2):
        for j in range(1,i):
            if i+2*j>m and i+j+2<m:
                R=m-i-j
                sem += w[R]*lam[i]*lam[j]//(Q**2*(i+1)*(j+1))
            if i+1+2*(j+1)>m:
                continue
            for k in range(1,j):
                R=m-i-j-k
                if not (3 < R <= k):
                    continue
                v = w[R]*lam[i]*lam[j]*lam[k]//Q**3
                if 2*(j+k)<=m:
                    den=(m-R)**2
                    v = v*max(0,den-4*(j+1)*(k+1))//den
                tri += v//((i+1)*(j+1)*(k+1))
    print("rank 1/2/3 contributions >=", float(pp.a),sem/Q,tri/Q)
    return pp + F(sem+tri,Q)


if __name__ == "__main__":
    g, h = omega_cells(100000, 9), euler_box()
    c1, c2 = F(271, 500), F(129, 200)
    c3 = F(63,100)
    for name, c, r in [("prime-only", c1, prime_barrier(c1,g,h)),
                       ("majority divisors (prime chains)", c2, majority_barrier(c2)),
                       ("majority divisors (three ranks)", c3, three_rank(c3,480))]:
        print(name, "c =", str(c), "lower integral certified >=", float(r.a), "exceeds 2:", r.a > 2)
