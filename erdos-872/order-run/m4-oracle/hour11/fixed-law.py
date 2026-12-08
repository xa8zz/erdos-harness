from fractions import Fraction as F
from functools import cache
from gzip import open as gzopen
from math import factorial
from pathlib import Path
from sys import argv


S = 10**23
M = 10**36
Q = 10**9
MS = 10**16
L = 10**14


def ceil(a, b):
    return -(-a//b)


def ratio(n, d):
    x, y = S*(n-d)//(n+d), ceil(S*(n-d), n+d)
    assert 0 <= x <= y <= ceil(S, 3)
    u, v, lo, hi = x, y, 0, 0
    for k in range(1, 65, 2):
        lo += 2*u//k
        hi += ceil(2*v, k)
        u = u*x*x//(S*S)
        v = ceil(v*y*y, S*S)
    assert 18*S < 8*65*3**65
    return lo, hi+1


L2, H2 = ratio(2, 1)


@cache
def logn(n):
    k = n.bit_length()-1
    l, h = ratio(n, 1 << k)
    return l+k*L2, h+k*H2


def move(x, P, totals):
    y = [0]*len(x)
    for i, row in enumerate(P):
        for j, w in row:
            y[j] += x[i]*w//totals[i]
    deficit = M-sum(y)
    assert 0 <= deficit <= sum(map(len, P))
    y[y.index(max(y))] += deficit
    return y, deficit


def main(work, source):
    with (work/"policy").open() as fp:
        assert list(map(int, fp.readline().split())) == [64, 0, 128, 32, 4, 4, 8, 2, 2, 8, 2]
        rows = [list(map(int, z.split())) for z in fp]
    with gzopen(source/"checks/recorded.quad.cost.gz", "rt") as fp:
        mass = list(map(int, fp.readline().split()))
        cost = [list(map(int, z.split())) for z in fp]
    bonus = list(map(int, (work/"bonus").read_text().split()))
    assert len(rows) == 512 and len(mass) == 304 and len(cost) == 8
    totals = list(map(sum, rows))
    buckets, state = [], []
    for j in range(304):
        if j < 128:
            r, b = 1, j//2
        elif j < 256:
            r, b = 2, 2*((j-128)//4)
        elif j < 288:
            r, b = 3, 8*((j-256)//4)
        else:
            r, b = 4, 8*((j-288)//2)
        buckets.append((r,b))
        state.append(256*(r == 1)+4*b)
    P, reward = [], []
    for i, row in enumerate(rows):
        dst, gain = {}, 0
        lag = (i//4 % 64)//16
        cc = cost[4*(i//256)+lag]
        lsum = logn(totals[i])[0]
        for j, w in enumerate(row):
            if w == 0:
                continue
            dest = state[j]+lag
            dst[dest] = dst.get(dest,0)+w
            gain += w*(logn(mass[j])[0]+lsum-logn(w)[1]-logn(MS)[1]
                       -H2 + bonus[j]*(S//L) - cc[j]*(S//Q))
        assert sum(dst.values()) == totals[i] and all(x % 4 == lag for x in dst)
        P.append(list(dst.items()))
        reward.append(gain//totals[i])
    # Twice choosing category zero reaches state 256 from any history.
    contraction = min(F(row[0], z) for row,z in zip(rows,totals))**2
    assert contraction > F(1, 125000)
    x = [0]*512
    x[256] = M
    for _ in range(120):
        x, _ = move(x, P, totals)
    y, e1 = move(x, P, totals)
    z, e2 = move(y, P, totals)
    residual = F(sum(abs(a-b) for a,b in zip(x,z))+2*(e1+e2), M)
    error = residual / contraction
    assert error < F(1, 10**24)
    gain = F(sum(a*b for a,b in zip(x,reward)), M*S) - error*F(max(map(abs,reward)), S)
    u0 = 10**64
    lg = [0]*304
    masses = [0]*304
    native = 4096
    den = 2*native**3
    npr = 0
    with (work/"fine").open() as fp:
        count = int(next(fp))
        seen = 0
        for ln in fp:
            txt = ln.split()
            j, ul, m = int(txt[0]), int(txt[1]), int(txt[-1])
            if j < 128:
                i = npr
                npr += 1
                assert j == i*128//native and ul == Q*i**3//den
                assert int(txt[2]) == ceil(Q*(i+1)**3, den)
                quote = (logn(den)[1]-3*logn(i)[0] if i
                         else logn(den)[1]+ceil(500*S, 199))
            else:
                quote = logn(Q)[1]-logn(ul)[0] if ul else logn(u0)[1]
            lg[j] += m*quote
            masses[j] += m
            seen += 1
        assert seen == count and masses == mass and npr == native
    slope = [ceil(sum(w*ceil(l, m) for w,l,m in zip(row,lg,mass)), total)
             for row,total in zip(rows,totals)]
    amp = max(F(MS*w,totals[i]*mass[j]) for i,row in enumerate(rows)
              for j,w in enumerate(row) if w)
    density = sum(F(2**(r*r),factorial(r-1)) for r in range(1,5))
    tail = F(4,10**16)*amp*density/(1-F(602,1000)-F(1,4))
    upper = F(sum(a*b for a,b in zip(x,slope)), M*S) + error*F(max(slope),S) + tail
    assert gain >= F(94941418874,L) and upper <= F(319937273165581,L)
    print("two-step global probability minorant", float(contraction),
          "stationary L1 error <", float(error))
    print("independent lower gain and upper slope x10^14",
          (gain*L).__floor__(), (upper*L).__ceil__())
    c = F(6018,10000)
    at_c = 2+2*(gain-(F(602,1000)-c)*upper)
    assert at_c >= F(500154769821204419,250000000000000000)
    print("independent certified .6018 lower x10^16", (at_c*MS).__floor__())


if __name__ == "__main__":
    main(Path(argv[1]), Path(argv[2]))
