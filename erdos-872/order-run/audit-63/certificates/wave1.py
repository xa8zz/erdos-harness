#!/usr/bin/env python3
"""Independent exact-endpoint certificates for the seven Wave 1 bounds."""

import argparse
import ast
import hashlib
import json
import struct
import subprocess
import tempfile
from array import array
from dataclasses import dataclass
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN, localcontext
from fractions import Fraction as F
from functools import cache
from math import factorial
from pathlib import Path


if not __debug__:
    raise SystemExit("The certificate requires Python assertions; remove -O.")


S = 10**16
Q = 10**13
CASES = (".3434", ".431", ".5019", ".53", ".545", ".55", ".551")
PARAMS = {".53": (360, 3000, 0, 0), ".545": (660, 4500, 720, 12),
          ".55": (3000, 30000, 3072, 48), ".551": (4800, 48000, 4608, 96)}


def ceil(a, b=1):
    assert b > 0
    return -(-a // b)


@cache
def directed(x, op, high):
    if (op, x) in (("ln", 1), ("exp", 0)):
        return F(op == "exp")
    with localcontext() as ctx:
        ctx.prec = 42
        ctx.rounding = ROUND_CEILING if high else ROUND_FLOOR
        d = Decimal(x.numerator) / Decimal(x.denominator)
        ctx.rounding = ROUND_HALF_EVEN
        y = getattr(d, op)()
        return F(y.next_plus() if high else y.next_minus())


@dataclass(frozen=True)
class Range:
    lo: F
    hi: F

    def __add__(self, b):
        b = bound(b)
        return Range(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Range(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + -bound(b)

    def __rsub__(self, b):
        return bound(b) + -self

    def __mul__(self, b):
        b = bound(b)
        x = [u*v for u in (self.lo, self.hi) for v in (b.lo, b.hi)]
        return Range(min(x), max(x))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = bound(b)
        assert b.lo * b.hi > 0
        return self * Range(1 / b.hi, 1 / b.lo)

    def __rtruediv__(self, b):
        return bound(b) / self

    def unary(self, op):
        assert op != "ln" or self.lo > 0
        return Range(directed(self.lo, op, False), directed(self.hi, op, True))

    def power(self, p):
        return (self.unary("ln") * p).unary("exp")

    def scaled(self, unit):
        return (unit * self.lo) // 1, ceil(unit * self.hi)


def bound(a, b=None):
    return a if isinstance(a, Range) else Range(F(a), F(a if b is None else b))


@cache
def euler():
    n = 10**6
    low = sum(S // k for k in range(1, n+1))
    harmonic = bound(F(low, S), F(low+n, S))
    return n * (-harmonic + bound(0, F(1, n))).unary("exp")


@cache
def buchstab_grid(m):
    left, right = array("Q", [S]) * (8*m+1), array("Q", [S]) * (8*m+1)
    for k in range(2*m, 9*m):
        i = k-m
        left[i+1] = left[i] + left[i-m] // (k-m+1)
        right[i+1] = right[i] + ceil(right[i-m+1], k-m)
    return left, right


@cache
def two(c):
    p, d = c.numerator, c.denominator
    goal = S**d
    l, h = 0, S
    while l+1 < h:
        x = (l+h)//2
        if x**d * 2**(d-p) <= goal:
            l = x
        else:
            h = x
    return bound(F(l, S), F(h, S))


@cache
def transform(c, m):
    assert c < 1 and c != 0
    L, H = buchstab_grid(m)
    el, eh = euler().scaled(S)
    wl = wh = S
    low = high = 0
    p, d = c.numerator, c.denominator
    a = d-p
    for j in range(8*m):
        x = d*(2*m+j)
        lo = m*L[j]//(m+j+1)-eh
        hi = ceil(m*H[j+1], m+j)-el
        next_l = wl*(x-a)//x
        next_h = ceil(wh*(2*x*(x-a)+a*(a+d)), 2*x*x)
        low += lo * (next_l if lo >= 0 else wh)
        high += hi * (wh if hi >= 0 else next_l)
        wl, wh = next_l, next_h
    tail = F(11, 10*factorial(10))
    integral = bound(F(low, m*S*S)-tail, F(high, m*S*S)+tail)
    return two(c) * (integral - bound(F(2*el, S), F(2*eh, S))/c)


def root_moment(b):
    assert b.lo > -1 or b.hi < -1
    return bound(b.lo/(1+b.lo), b.hi/(1+b.hi))


def prime_integral(c, stride=1):
    count = 80 if stride == 1 else 64
    step = 2**stride
    inner = sum(F(1, step**j)/(stride*j+1-c) for j in range(count))
    tail = F(step, (step-1)*step**count)/(stride*count+1-c)
    return two(c)*bound(inner, inner+tail)


def summed(cells):
    lo = hi = 0
    for cell in cells:
        a, b = cell.scaled(S)
        lo, hi = lo+a, hi+b
    return bound(F(lo, S), F(hi, S))


def coupon_integral(c, m, moment, prime):
    n = 12*m
    g = F(27, 64)
    l = bound(F(3, 4)).unary("ln")

    def first():
        for j in range(4*m, 6*m):
            t = bound(F(j, n), F(j+1, n))
            h = F(2, 3)*((1-t)*3*l).unary("exp")
            yield (h-g)*(1-t).power(-c)/(n*t)

    def second():
        small = (12*bound(F(1, n)).power(2-c)/(2-c)).hi
        yield bound(-small, small)
        for j in range(1, 4*m):
            u = bound(F(j, n), F(j+1, n))
            r = (1/(1-2*u) if j < 3*m else (1-2*u)/u).unary("ln")
            s = r if j < 2*m else (2-3*u).unary("ln")
            yield u.power(-c)*((1/(2*(1+u))-g)*r-s/(18*(1+u)))/(n*(1-u))

    j1, j2 = summed(first()), summed(second())
    tilted = prime_integral(c, 2)
    return tilted+(g+j1)*(moment-prime)+j2, tilted, j1, j2


def powers(c, n):
    return [(0, 0)]+[bound(F(i, n)).power(c).scaled(Q) for i in range(1, n+1)]


def cap_table(c, n, moment, prime):
    p = powers(-c, n)
    half = n//2
    lower, upper = [0]*(n+1), [0]*(n+1)
    lower[half], upper[half] = (moment-prime).scaled(Q)
    for x in range(half, n-1):
        lower[x+1] = lower[x]+p[n-x][0]//(x+1)
        upper[x+1] = upper[x]+ceil(p[n-x-1][1], x)
    lower[n], upper[n] = moment.scaled(Q)
    for x in range(half-1, 0, -1):
        left = n*x//(n-x)
        right = ceil(n*(x+1), n-x-1)
        if left <= x:
            break
        assert x < left <= right <= n
        lower[x] = max(0, lower[x+1]-ceil(upper[right]*p[n-x-1][1], x*Q))
        upper[x] = upper[x+1]-lower[left]*p[n-x][0]//((x+1)*Q)
        assert 0 <= lower[x] <= upper[x]
    return lower


def prefix(c, m, caps, rich, binary):
    lp = bound(F(3, 4)).unary("ln")
    base = [0]
    entropy = [0]
    for i in range(1, m//2+1):
        old = (bound(F(27, 64)) if 3*(i+1) <= m else bound(F(3, 8)) if 3*i < m else
               F(2, 3)*(3*(1-F(i, m))*lp).unary("exp"))
        base.append(old.scaled(Q)[0])
        k = m//(i+1)
        entropy.append((k*bound(1+F(1, k)).unary("ln")).scaled(Q)[0])
    power = [lo for lo, _ in powers(-c, m)]
    data = b"".join(struct.pack(f"<{len(xs)+1}q", len(xs), *xs)
                    for xs in (caps, power, base, entropy))
    run = subprocess.run([binary, str(m), str(int(rich))], input=data, capture_output=True)
    if run.returncode:
        raise RuntimeError(f"prefix reducer exited {run.returncode}: {run.stderr.decode()}")
    gains, cells, masses = [list(map(int, line.split())) for line in run.stdout.splitlines()]
    return gains, cells, masses


def exp_grid(i):
    y = ceil(640000*Q, 640000+i)
    for _ in range(6):
        y = ceil(y*y, Q)
    return y


def transfer(c, n, bins, composite, cross_a):
    assert n % (2*bins) == n % 12 == 0
    width = n//(2*bins)
    edge = [(F(j, 2*bins), F(j+1, 2*bins)) for j in range(bins)]
    prices = []
    eta = [0]+[(j*bound(1+F(1, j)).unary("ln")).scaled(Q)[0]
               for j in range(1, 2*n+1)]
    for i in range(n//2):
        u = F(i, n)
        basic = ceil(Q/(1+u))
        j = (2*n)//(i+1)
        left = min(basic, exp_grid(10000*eta[j]*i//(Q*n)))
        row = [ceil(left*exp_grid(8900*i*i//(n*n)), Q)]
        for l, h in edge:
            t = u*(1-h)
            cap = 1//t if t else 0
            first = F(cap, 1+cap) if t else F(1)
            row.append(min(basic, ceil(Q*first/((1+u*l)*(1+4*u*u*l*(1-l))))))
        prices.append(row)
    B = [[0]*(bins+1) for _ in range(bins+1)]
    power = powers(1-c, n)
    for i, row in enumerate(prices):
        mass = F(power[i+1][1]-power[i][0], Q)/((1-c)*(1-F(i+1, n)))
        for j, x in enumerate(row):
            B[1+i//width][j] += ceil(mass*x)
    savings = [0]*(bins+1)
    w = powers(-c, n)
    nd = 2*bins
    for a in range(n//3, n//2):
        for b in range(max(n//4, (n-a)//2+1), min(a, n-a-2)):
            R = n-a-b
            u = R-2
            assert 0 <= u < n//2
            old = (n*Q)//(n+R)
            A, D = n//(a+1), n//(b+1)
            for col, cost in enumerate(prices[u]):
                l, h = (col-1, col) if col else (nd, nd)
                scale = n*n*nd
                cost = ceil(cost*scale, scale+4*b*u*l)
                if col and 2*((b+1)*nd+R*(nd-l)) < n*nd:
                    cost = ceil(cost*scale, scale+4*b*u*(nd-h))
                if col and cross_a:
                    if 2*((a+1)*nd+R*h) < n*nd:
                        cost = ceil(cost*scale, scale+4*a*u*l)
                    if 2*((a+1)*nd+R*(nd-l)) < n*nd:
                        cost = ceil(cost*scale, scale+4*a*u*(nd-h))
                reduction = max(0, old-cost)*A*D//((A+1)*(D+1))
                savings[col] += reduction*w[R][0]//(Q*(a+1)*(b+1))
    B[0] = [ceil(composite*Q)-s for s in savings]
    return B, savings


def witness(B):
    v = [Q]*len(B)
    for _ in range(30):
        aux = [sum(a*b for a, b in zip(row, v, strict=True)) for row in B]
        largest = max(aux)
        v = [max(1, (2*x*Q+largest)//(2*largest)) for x in aux]
    return v


def verify(B, v):
    assert len(B) == len(v) and all(x > 0 for x in v)
    assert all(len(row) == len(v) and min(row) >= 0 for row in B)
    totals = [sum(a*b for a, b in zip(row, v, strict=True)) for row in B]
    margins = [2*Q*x-y for x, y in zip(v, totals, strict=True)]
    assert min(margins) > 0
    quotients = [F(y, Q*x) for x, y in zip(v, totals, strict=True)]
    return max(quotients), quotients.index(max(quotients)), margins


def serial(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, Range):
        return [str(x.lo), str(x.hi)]
    raise TypeError(type(x))


def digest(x):
    return hashlib.sha256(json.dumps(x, separators=(",", ":")).encode()).hexdigest()


def show(x, digits=15, high=True):
    d = 10**digits
    k = ceil(x*d) if high else x*d//1
    s = str(abs(k)).zfill(digits+1)
    return ("-" if k < 0 else "") + s[:-digits] + "." + s[-digits:]


def audit_lean(path, label, B):
    text = path.read_text()
    matrix = ast.literal_eval(text.split(f"def matrix{label} : List (List ℕ) := ")[1]
                              .split("\ndef vector")[0].strip())
    vector = ast.literal_eval(text.split(f"def vector{label} : List ℕ := ")[1].splitlines()[0])
    assert matrix == B
    ratio, row, margins = verify(matrix, vector)
    return dict(raw_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                vector_sha256=digest(vector), maximum=ratio, row=row, minimum_margin=min(margins))


def run(case, out, binary, lean):
    c = F(case)
    b = transform(c, 120000 if c < F(".5") else 100000)
    moment, prime = root_moment(b), prime_integral(c)
    data = dict(exponent=case, euler_scaled=euler().scaled(S), transform=b, moment=moment, prime=prime)
    if case == ".3434":
        other = transform(F(".3435"), 120000)
        assert b.hi < -2 < other.lo
        data["neighbor_transform"] = other
        print(case, "transform", show(b.lo, high=False), show(b.hi), flush=True)
    elif case == ".431":
        terms = [root_moment(transform(c-k, 120000))-prime_integral(c-k) for k in (2, 4)]
        upper = (moment.hi+prime.hi+terms[0].hi)/2+F(9, 16)*terms[1].hi
        assert upper < 2
        data.update(upper=upper, shifted_composite_moments=terms)
        print(case, "upper", show(upper), flush=True)
    else:
        gamma, tilt, j1, j2 = coupon_integral(c, 500, moment, prime)
        data.update(gamma=gamma, tilt=tilt, j1=j1, j2=j2)
        if case == ".5019":
            assert gamma.hi < 2
            print(case, "upper", show(gamma.hi), flush=True)
        else:
            m, n, grid, bins = PARAMS[case]
            caps = cap_table(c, n, moment, prime)
            gains, cells, masses = prefix(c, m, caps, m >= 3000, binary)
            data.update(caps_sha256=digest(caps), prefix_gains=gains, prefix_cells=cells, prefix_masses=masses)
            scalar = gamma.hi-F(sum(gains), Q)
            if not bins:
                assert scalar < 2
                data["upper"] = scalar
                print(case, "upper", show(scalar), "savings", gains, flush=True)
            else:
                comp = scalar-tilt.lo
                for cross_a in ([False, True] if case == ".545" else [True]):
                    B, savings = transfer(c, grid, bins, comp, cross_a)
                    v = witness(B)
                    ratio, row, margins = verify(B, v)
                    result = dict(composite=comp, savings=savings, matrix=B, vector=v,
                                  matrix_sha256=digest(B), vector_sha256=digest(v),
                                  maximum=ratio, worst_row=row, margins=margins)
                    label = "550" if case == ".55" else None
                    if case == ".545" and not cross_a:
                        label = "545"
                    if lean and label:
                        result["lean_comparison"] = audit_lean(lean/f"Matrix{label}.lean", label, B)
                    data["matrix_head" if cross_a else "matrix_published"] = result
                    print(case, "head" if cross_a else "historical", "upper", show(ratio),
                          "savings", gains, "matrix", result["matrix_sha256"], flush=True)
    payload = json.dumps(data, default=serial, sort_keys=True, separators=(",", ":"))+"\n"
    dest = out/f"wave1{case}.json"
    dest.write_text(payload)
    print(hashlib.sha256(payload.encode()).hexdigest(), dest.name, flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cases", choices=CASES, nargs="+", default=CASES)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--lean-comparison", type=Path, help="optional OrderAudit directory (comparison only)")
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        binary = str(Path(tmp)/"prefix")
        if any(x in PARAMS for x in a.cases):
            subprocess.run(["c++", "-O3", "-std=c++20", str(Path(__file__).with_suffix(".cpp")),
                            "-o", binary], check=True)
        for case in a.cases:
            run(case, a.out, binary, a.lean_comparison)


if __name__ == "__main__":
    main()
