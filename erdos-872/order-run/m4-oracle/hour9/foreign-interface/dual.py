"""Independent rational enclosures of the ternary dual and residue repairs."""

from fractions import Fraction as F


Q = 10**12


def root(c, n):
    lo, hi = Q, 2*Q
    goal = (n+1)*Q**c
    while hi-lo > 1:
        m = (hi+lo)//2
        if n*m**c <= goal:
            lo = m
        else:
            hi = m
    return F(lo,Q),F(hi,Q)


def weight(y):
    n = (1/(y-1)).__ceil__()
    return y**n/n


def num(v):
    ans = F(1)
    for j, m in ((4,1),(15,3),(37,7)):
        ans *= (1+weight(v**j))**m
    return ans


def main():
    lo, hi = root(37,1)
    best = num(lo)/hi**308
    count, upper = 0, F(0)
    for j in (4,15,37):
        for i in range(1,301):
            if (j,i)==(37,1):
                continue
            a,b = root(j,i)
            if b <= F(1001,1000):
                continue
            count += 1
            upper = max(upper, num(b)/a**308)
    repairs = []
    for h in range(37):
        v = min((hi**4*F(13,14))**a*(F(4,3)/lo**15)**b
                for a in range(37) for b in range(3) if (4*a-15*b-h)%37==0)
        repairs.append(v)
    assert count==340 and 100*best > 101*upper
    assert max(repairs) < F(10192,10000)
    # 1.01 exceeds exp(11*0.0007), via exp(x)<=1/(1-x).
    assert F(101,100)*(1-F(77,10000))>1
    p = [w/(1+w) for w in (weight(lo**j) for j in (4,15,37))]
    n = [v*m/11 for v,m in zip(p,(1,3,7))]
    p2 = [w/(1+w) for w in (weight(hi**j) for j in (4,15,37))]
    n2 = [v*m/11 for v,m in zip(p2,(1,3,7))]
    assert sum(n)>F(55,100)
    assert sum(x*y for x,y in zip(n,(4,15,37)))>F(175,10)
    assert sum(x*y for x,y in zip(n2,(4,15,37)))<F(176,10)
    assert sum(x*y for x,y in zip(n2,(52,60,37)))<24
    assert sum(x*y for x,y in zip(n,(52,60,74)))>39
    print("competing breakpoints", count, "leading lower", float(best), "runner-up upper", float(upper))
    print("37 worst residue loss upper",float(max(repairs)), "marked fraction lower",float(sum(n)))


if __name__ == "__main__":
    main()
