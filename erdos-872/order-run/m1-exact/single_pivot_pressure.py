"""All-rank integer lower signs for the pure single-minimum-pivot pressure."""

from fractions import Fraction as F
from functools import lru_cache


S = 10**12


def floor(x):
    return x.numerator//x.denominator


def root_floor(x, n):
    lo,hi = 0,S+1
    while hi-lo>1:
        m=(hi+lo)//2
        if m**n*x.denominator<=S**n*x.numerator:
            lo=m
        else:
            hi=m
    return F(lo,S)


@lru_cache(maxsize=100000)
def price(k):
    if k>=S:
        return 1
    num=60*k**4-30*k**3+20*k*k-15*k+12
    den=60*k**5
    return (S*num+den-1)//den


def sign(d, u, grid):
    a,b=d.numerator,d.denominator
    mass=root_floor(u**a,b)/d
    mu=lambda k: u**k*d/(d+k)
    m=mu(1)
    q=sum(mu(k) for k in range(1,33))+mu(33)/(1-u)
    entropy=sum(mu(k)/k for k in range(1,33))
    weights=[(i+1)**a-i**a for i in range(grid)]
    ends=[u.numerator*i**b for i in range(grid+1)]
    D=u.denominator*grid**b
    D2=D*D-1
    first=0
    for i,x in enumerate(ends[1:]):
        for j,y in enumerate(ends[:-1]):
            k=D2//(x*(D-y))
            first+=weights[i]*weights[j]*price(k)
    first=F(first,S*grid**(2*a))
    second=(1-m)*(m*m/(1-u*u)+q*m)
    tail=q*(1-m)*(2*m)**2/(1-2*m)
    lower=mass*(1+entropy-first-second-tail)
    assert lower>2
    return floor(lower*S)


if __name__=="__main__":
    for d,u in [(F(7,20),F(19,50)),(F(3,8),F(99,200))]:
        print("c =",1-d,"max residual =",u,"single-pivot pressure >=",
              f"{sign(d,u,256)}/{S} > 2")
