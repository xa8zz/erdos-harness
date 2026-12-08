from fractions import Fraction as F
from functools import lru_cache
from sys import argv

from dimer_sign_inputs import Q, MS, PS, floor, ceil


def powerer(e):
    @lru_cache(None)
    def pw(x):
        p, d = e.numerator, e.denominator
        n = PS**d * x.numerator**p // x.denominator**p
        if not n:
            return 0
        v = max(1, int(float(PS)*float(x)**float(e)*(1+1e-12))+3)
        while v**d < n:
            v *= 2
        while True:
            w = ((d-1)*v + n//v**(d-1))//d
            if w >= v:
                assert v**d <= n < (v+1)**d
                return v
            v = w
    return pw


def inputs(proposal, pg, dg, ag, path, c):
    e = 1 - F(c)
    assert 0 < e < 1
    pw = powerer(e)
    _, _, cp, cd, ca = map(int, open(proposal).readline().split()[:5])
    assert pg%cp == dg%cd == ag%ca == 0 and dg%4 == 0
    data = []
    def add(cat, u, v, al, ah, bl, bh, m):
        if floor(MS*m) > 0:
            data.append((cat, floor(Q*u), ceil(Q*v), floor(Q*al), ceil(Q*ah),
                         floor(Q*bl), ceil(Q*bh), floor(MS*m)))
    for i in range(pg):
        u, v = F(i**3, 2*pg**3), F((i+1)**3, 2*pg**3)
        add(i*cp//pg, u, v, 1-v, 1-u, 0, 0,
            F(pw(v)-pw(u)-1, PS)/e/(1-u))
    for i in range(dg):
        u, v = F(i, 3*dg), F(i+1, 3*dg)
        w = F(v*pw(v)-u*(pw(u)+1), PS)/(1+e)*min(F(1, 2), (1-3*v)/(2*v))/ag
        for j in range(ag):
            vs = []
            for t in u, v:
                lo, hi = (1-t)/2, min(F(1, 2), 1-2*t)
                for s in F(j, ag), F(j+1, ag):
                    a = lo+(hi-lo)*s
                    vs.append((a, 1-t-a))
            al, ah = min(a for a, _ in vs), max(a for a, _ in vs)
            bl, bh = min(b for _, b in vs), max(b for _, b in vs)
            add(cp+(i*cd//dg)*ca+j*ca//ag, u, v, al, ah, bl, bh, w/(ah*bh))
    with open(path, "w") as out:
        print(len(data), file=out)
        for x in data:
            print(*x, file=out)


if __name__ == "__main__":
    inputs(argv[1], *map(int, argv[2:5]), argv[5], argv[6])
