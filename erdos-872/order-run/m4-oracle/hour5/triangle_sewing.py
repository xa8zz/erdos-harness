from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def normalized(rng):
    n = rng.randrange(2, 10)
    u = [F(rng.randint(1, 24), 50) for _ in range(n)]
    g = [F(rng.randint(2, 16), 16) for _ in range(n)]
    a = rng.randrange(1, 6)
    s = [F(rng.randint(1, 25)) for _ in range(a)]
    p = [F(rng.randint(1, 100), 10**9) for _ in range(a)]
    W = F(rng.randint(1, 100), 100)
    K = 4
    A = sum(s)
    X = A / prod(u)
    x = [(1-v) * prod(u[:j]) for j, v in enumerate(u)]
    bills = F(0)
    for j in range(n):
        for mask in range(1 << (n-j-1)):
            for old in range(1, 1 << a):
                i = (old & -old).bit_length()-1
                bills += prod(g[:j]) * K * p[i] * s[i] / (X*x[j])
    E = sum(2**(a-i) * p[i] * s[i] for i in range(a))
    z = E/(W*A)
    b = [2*v/y for v, y in zip(u, g)]
    c = [2*(1-v)/y for v, y in zip(u, g)]
    kap = F(K, 2) * z * sum(v/((1-v)*y) * prod(b[j+1:])
                             for j, (v, y) in enumerate(zip(u, g)))
    assert bills == W*prod(g)*kap
    if kap >= 1:
        return
    P = [y/2**n for y in p]
    P.extend(W*prod(g[j+1:])/2**n for j in reversed(range(n)))
    S = s + [X*x[j] for j in reversed(range(n))]
    EE = sum(2**(a+n-i)*P[i]*S[i] for i in range(a+n))
    WW = W*prod(g)*(1-kap)/2**n
    assert EE/(WW*X) == (z*prod(b) + sum(y*prod(b[:j]) for j, y in enumerate(c)))/(1-kap)
    assert kap <= F(K,4)*z/(1-max(u))*sum(prod(b[j:]) for j in range(n))


def correlated_tree(rng):
    d = rng.choice([3, 4])
    m = rng.choice([4, 6])
    g = [F(rng.randrange(1, m//2+1)*2, m) for _ in range(d)]
    leaves = list(product(range(m), repeat=d))
    cost = {t: F(rng.randrange(5)) if rng.randrange(7)==0 else F(0) for t in leaves}
    bans = [set(rng.sample(list(product(range(m), repeat=j+1)), rng.randrange(3)))
            for j in range(d)]
    bill = [F(rng.randrange(6), 25) for _ in range(d)]
    nominal = F(len(leaves), 2**d)*prod(g) - sum(cost.values())/2**d
    nominal -= sum(F(len(B)*m**(d-j-1), 2**d)*prod(g[j+1:]) for j, B in enumerate(bans))
    nominal -= F(len(leaves), 2**d) * sum(q*prod(g[:j]) for j, q in enumerate(bill))
    for j in range(d):
        for u in product(range(m), repeat=j):
            v = u + tuple(rng.randrange(m) for _ in range(d-j))
            cost[v] += bill[j]*m**(d-j)

    def walk(q):
        if len(q)==d:
            v=max(F(0),1-cost[q]);return v,v,F(0)
        j=len(q)
        candidates=[]
        for i in range(m):
            t=q+(i,)
            candidates.append((F(0),)*3 if t in bans[j] else walk(t))
        candidates.sort()
        formal=candidates[:int(g[j]*m)]
        chosen=formal[::2]
        ideal=sum((v[0] for v in formal),F(0))/2
        actual=sum((v[1] for v in chosen),F(0))
        exc=ideal-sum(v[0] for v in chosen)
        assert 0<=exc<=formal[-1][0]/2
        error=exc+sum(v[2] for v in chosen)
        assert actual+error==ideal
        return ideal,actual,error
    v,raw,loss=walk(())
    assert v>=nominal and raw>=nominal-loss
    return nominal>0,loss>0


def main():
    rng=Random(872065)
    for _ in range(180):
        normalized(rng)
    rows=[correlated_tree(rng) for _ in range(240)]
    print("180 exact low-support/high-mask coefficient enumerations")
    print("240 hostile conditional signed trees;",sum(a for a,b in rows),"positive floors;",
          sum(b for a,b in rows),"nontrivial adjacent-pair errors")


if __name__=="__main__":
    main()
