"""Independent exact 128-state invariant, KL lower and raw old-book drift."""

from fractions import Fraction as F
from functools import cache
from math import gcd
from pathlib import Path
from sys import argv


S = 10**17
L = 10**14
Q = 10**9
MS = 10**16


def atanh_lower(a, b):
    assert 0 <= a <= b//3
    v, w, s = a, b, 0
    for j in range(1, 69, 2):
        s += 2*S*v//(w*j)
        v *= a*a
        w *= b*b
    return s


l2 = atanh_lower(1, 3)


@cache
def logbox(n):
    k = n.bit_length()-1
    d = 1 << k
    g = gcd(n-d, n+d)
    x = atanh_lower((n-d)//g, (n+d)//g)
    return x+k*l2, x+35+k*(l2+35)


def solve(a):
    """Bareiss over Z followed by exact back-substitution."""
    n = len(a)
    d = 1
    for k in range(n-1):
        q = next(i for i in range(k, n) if a[i][k])
        a[k], a[q] = a[q], a[k]
        p, row = a[k][k], a[k]
        for i in range(k+1, n):
            r = a[i]
            t = r[k]
            for j in range(k+1, n+1):
                r[j] = (p*r[j] - t*row[j])//d
            r[k] = 0
        d = p
    x = [F(0)]*n
    for i in reversed(range(n)):
        x[i] = (a[i][-1]-sum(a[i][j]*x[j] for j in range(i+1, n)))/F(a[i][i])
    return x


def main(directory):
    directory = Path(directory)
    with (directory/"p").open() as f:
        assert list(map(int, f.readline().split())) == [16,0,128,32,4,4,8,2,2,8,2]
        pol = [list(map(int, line.split())) for line in f]
    with (directory/"out").open() as f:
        mass = list(map(int, f.readline().split()))
        cost = [list(map(int, line.split())) for line in f]
    bonus = list(map(int, (directory/"bonus").read_text().split()))
    n = len(pol)
    assert n == 128 and len(mass) == 304 and len(cost) == 8
    sums = list(map(sum, pol))
    P = [[0]*n for _ in range(n)]
    rew, hgen, hend, byrank = [], [], [], []
    for i, row in enumerate(pol):
        now_bin = i//4 % 16
        h = (i//64)*4+now_bin//4
        reward = third = end = 0
        rk = [0]*4
        for j, w in enumerate(row):
            if not w:
                continue
            if j < 128:
                rr, ub, b = 1, F((j+1)**3,2*128**3), j//8
            elif j < 256:
                rr, ub, b = 2, F((j-128)//4+1,96), (j-128)//8
            elif j < 288:
                rr, ub, b = 3, F((j-256)//4+1,32), 2*((j-256)//4)
            else:
                t = (j-288)//2+1
                rr, ub, b = 4, F(t,32+t), 2*(t-1)
            nxt = 64*(rr==1) + 4*b + now_bin//4
            P[nxt][i] += w
            z = cost[h][j]*(S//Q)
            reward += w*(logbox(mass[j])[0]+logbox(sums[i])[0]
                         -logbox(MS)[1]-logbox(w)[1]-(l2+35)
                         +bonus[j]*(S//L)-z)
            third += w*3**rr*ub
            end += w*(rr*(l2+35)+logbox(ub.numerator)[1]-logbox(ub.denominator)[0]+z)
            rk[rr-1] += w
        rew.append(F(reward,sums[i]*S))
        hgen.append(third/sums[i])
        hend.append(F(end,sums[i]*S))
        byrank.append(rk)
    assert all(sum(col) == sums[i] for i, col in enumerate(zip(*P)))
    A = [row.copy() for row in P]
    for i in range(n):
        A[i][i] -= sums[i]
        A[i].append(0)
    A[-1] = sums+[1]
    x = solve(A)
    pi = [a*s for a,s in zip(x,sums)]
    assert min(pi)>0 and sum(pi)==1
    assert all(sum(x[j]*v for j,v in enumerate(row))==pi[i] for i,row in enumerate(P))
    surplus = sum(a*b for a,b in zip(pi,rew))
    r = (2*(1+surplus)*L).__floor__()
    assert r >= 200024248463124 and max(hgen) < F(489,1000) and max(hend)<-2
    print("exact invariant states",n,"stationary surplus x10^14",int(surplus*L))
    print("alternate directed pressure",r,"/ 10^14")
    print("max row E[3^r u], raw end-debt",float(max(hgen)),float(max(hend)))
    print("stationary rank 2/3/4 rates",
          *[float(sum(v*row[k] for v,row in zip(x,byrank))) for k in (1,2,3)])


if __name__ == "__main__":
    main(argv[1])
