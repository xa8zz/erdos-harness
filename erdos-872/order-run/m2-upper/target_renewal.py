"""Rational upper transfer for the balanced-packet chain family (not the full game)."""

from fractions import Fraction as F


def ceil_fraction(x):
    return -(-x.numerator//x.denominator)


def ceil_power(x, p, q, scale=1000000):
    if not x:
        return F()
    goal = x.numerator**p * scale**q
    den = x.denominator**p
    if q>32:
        n=int(scale*float(x)**(p/q))
        for hi in (n+1,n,n+2):
            if hi>0 and (hi-1)**q*den<goal<=hi**q*den:
                return F(hi,scale)
    lo, hi = 0, scale
    while hi**q*den < goal:
        hi *= 2
    while lo+1 < hi:
        m = (lo+hi)//2
        if m**q*den >= goal:
            hi = m
        else:
            lo = m
    assert hi**q*den >= goal and (hi-1)**q*den < goal
    return F(hi, scale)


def check(cells_t=256, cells_state=64):
    K, slope = F(7,5), F(3,20)
    states = [F(i, 2*cells_state) for i in range(cells_state+1)]
    totals = [0]*cells_state
    scale = 10**9
    for j in range(cells_t):
        lo, hi = F(j,cells_t)**3, F(j+1,cells_t)**3
        vl, vh = F(1,2)-K*lo/4, F(1,2)-K*hi/4
        mass = 3*ceil_power(vl/(1+lo), 1, 3)/cells_t
        for i, (al, ah) in enumerate(zip(states, states[1:])):
            h = (1+al*lo)/(2+4*al*lo)
            destination_lower = (1+al*hi)*vh/(1+hi)
            ratio = (1-slope*destination_lower)/(1-slope*ah)
            totals[i] += ceil_fraction(scale*mass*h*ratio)
    upper = F(max(totals), scale)
    assert upper < 1
    return upper


if __name__ == "__main__":
    v = check()
    print(f"Upper 2/3 target-family transfer: max Kf/f <= {v} = {float(v):.9f} < 1")
