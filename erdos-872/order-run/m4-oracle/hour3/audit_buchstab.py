from fractions import Fraction as F
from math import factorial
from sys import argv


N, d, m, prec = 24, 46, 4, 54
if len(argv) >= 5:
    N, d, m, prec = map(int, argv[1:5])
scale = 10**prec
c = F(argv[5]) if len(argv)>5 else F(7,12)
assert 0<c<1
h = F(1, m)


def snap(x):
    return F(round(x * scale), scale)


def snap_up(x):
    return F(-(-x.numerator * scale // x.denominator), scale)


def root_box(x, e):
    y = x**e.numerator
    k = e.denominator
    n = y.numerator * scale**k // y.denominator
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    assert lo**k <= n <= hi**k
    return F(lo, scale), F(hi, scale)


def quo(p, a, e):
    q, t = [], 0
    for x in p:
        t = (x - h*t)/a
        q.append(t)
    return q, (e+h*abs(t))/a


def product(x, y):
    return (min(a*b for a in x for b in y), max(a*b for a in x for b in y))


def minus(x,y):
    return x[0]-y[1], x[1]-y[0]


def fmt(v, high=False, digs=30):
    k = 10**digs
    t = -(-v.numerator*k // v.denominator) if high else v.numerator*k // v.denominator
    return f"{'-' if t<0 else ''}{abs(t)//k}.{abs(t)%k:0{digs}d}"


def out(label, bounds):
    print(label, fmt(bounds[0]), fmt(bounds[1],True))


polys, errors = [], []
total = (F(0), F(0))
for j in range((N-1)*m):
    a = 1 + F(j, m)
    if a < 2:
        p, eps = [F(1)]+[F(0)]*d, F(0)
    else:
        prev = polys[j-m]
        q = [prev[0] / (a-1)]
        for v in prev[1:-1]:
            q.append((v-h*q[-1])/(a-1))
        eps = errors[-1]+h*errors[j-m]/(a-1)
        eps += h*abs(h*q[-1]-prev[-1])/((d+1)*(a-1))
        raw = [sum(polys[-1])]+[h*r/i for i,r in enumerate(q,1)]
        p = [snap(v) for v in raw]
        eps += sum(abs(v-w) for v,w in zip(raw,p))
        eps = snap_up(eps)
    polys.append(p)
    errors.append(eps)

    q, eq = quo(p,a,eps)
    b = [F(1)]
    for k in range(d+1):
        b.append(b[-1]*(c-1-k)*h/((1+a)*(k+1)))
    eb = abs(b.pop())
    exact = sum(x*sum(y/F(i+k+1) for k,y in enumerate(b)) for i,x in enumerate(q))
    err = eq+eb*sum(map(abs,q))
    jl,jh = product((h*(exact-err),h*(exact+err)), root_box(1+a,c-1))
    total = -snap_up(-(total[0]+jl)), snap_up(total[1]+jh)

omega_N = sum(polys[-1])/N
limit_err = errors[-1]/N+F(1,factorial(N+1))
omega_inf = omega_N-limit_err,omega_N+limit_err
main = product(omega_inf,root_box(F(1+N),c))
tail = F(N+2,(N+1)*factorial(N+1))
B = (total[0]-main[1]/c-tail,total[1]-main[0]/c+tail)
assert B[1] < -1
M = tuple(v/(v+1) for v in B)
q = 180
part = sum(1/(2**k*(1-c+k)) for k in range(q))
I = product(root_box(F(2),c-1),(part,part+2/(2**q*(1-c+q))))
H = F(1)
from itertools import combinations
from math import prod
for size in [1,2,3]:
    for atom in combinations([F(1,2),F(1,4),F(1,8),F(1,8)],size):
        H /= 1+size**size*prod(atom)
for label,box in [('h',omega_inf),('B',B),('M',M),('I',I),('M-I',minus(M,I)),('H4*(M-I)',product((H,H),minus(M,I)))]:
    out(label,box)
