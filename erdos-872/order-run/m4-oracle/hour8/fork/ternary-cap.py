from fractions import Fraction
from functools import lru_cache
from math import comb


@lru_cache(None)
def balanced(total, dimensions):
    n, r = divmod(total, dimensions)
    return n**(dimensions-r)*(n+1)**r


def optimum(cap):
    best, opts = 0, []
    for h in range(154,1+(cap-15*66-4*22)//37):
        for m in range(66,1+(cap-37*h-4*22)//15):
            l=(cap-37*h-15*m)//4
            p=balanced(l,22)*balanced(m,66)*balanced(h,154)
            if p>best:
                best,opts=p,[]
            if p==best:
                opts.append((l,m,h))
    return best,opts


number=comb(242,22)*comb(220,66)
for cap,expected in [(13552,(289,264,228)),(13553,(293,263,228))]:
    b,opts=optimum(cap)
    assert opts==[expected] and number>30*b
    print(cap,expected,b, float(Fraction(number,b)))
