"""Upper sign of the optimistic depth-two fresh law with sixfold seams."""

from fractions import Fraction as F


S = 10**15


def ceil(x):
    return -((-x.numerator)//x.denominator)


def cube_upper(x):
    lo, hi = 0, S+1
    while hi-lo>1:
        mid = (lo+hi)//2
        if mid**3*x.denominator >= x.numerator*S**3:
            hi = mid
        else:
            lo = mid
    assert hi**3*x.denominator>=x.numerator*S**3
    return F(hi,S)


def measure(x):
    s = sum((3*x**j/(3*j+1) for j in range(64)), F())
    return cube_upper(x)*(s+3*x**64/(1-x))


def integral(j, t):
    a = F(3*j+4,3)
    coef, s = F(1), F()
    for h in range(80):
        s += 3*coef/(3*h+1)
        coef *= t*(a+h)/(1+h)
    ratio = t*(a+80)/81
    assert ratio<1
    return cube_upper(t)*(s+3*coef/((3*80+1)*(1-ratio)))


def bound():
    t, K, J = F(1,7), 4096, 24
    first, second = measure(F(1,2)), measure(t)
    series = [0]*(J+1)
    for h in range(3,K+1):
        r = cube_upper(F(1,h))/(h*(h+1))
        for j in range(J+1):
            series[j] += ceil(S*r)
            r /= h
    value = F(2,3)*first*second
    value += sum(F(3*a,S*(3*j+1))*integral(j,t) for j,a in enumerate(series))
    x_max = F(1,3)/(1-t)
    value += second*x_max**(J+1)/(1-x_max)
    value += second*measure(F(1,K+1)/(1-t))/(K+1)
    return ceil(value*S/4)


if __name__ == "__main__":
    out = bound()
    assert out < S
    print(f"R>=6: optimistic d=2 amplitude at c=2/3 is at most {out}/{S} < 1")
