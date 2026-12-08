"""Exact Hanner thermograms for small frozen-core fibers and their coupled sum."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import isqrt, lcm, log


def value(curve, t):
    for l, a, b in reversed(curve):
        if l <= t:
            return a*t+b
    raise AssertionError


def line(curve, t):
    return next((a,b) for l,a,b in reversed(curve) if l <= t)


def compact(parts):
    result = []
    for l, a, b in parts:
        if not result or result[-1][1:] != (a,b):
            result.append((l,a,b))
    return tuple(result)


def env(curves, op, limit):
    starts = sorted({limit, *(l for c in curves for l,_,_ in c if l < limit)})
    parts = []
    for lo, hi in zip(starts, starts[1:]):
        opts = {}
        for c in curves:
            a,b = line(c,lo)
            opts[a] = op(b,opts.get(a,b))
        gaps = {lo, hi}
        if len(opts) > 1:
            (a,b),(g,h) = opts.items()
            t = F(h-b, a-g)
            if lo < t < hi:
                gaps.add(t)
        gs = sorted(gaps)
        for x,y in zip(gs,gs[1:]):
            a,b = op(opts.items(), key=lambda ab:ab[0]*(x+y)/2+ab[1])
            parts.append((x,a,b))
    return compact(parts)


class Thermo:
    def __init__(self, q, weights, labels=None):
        self.q, self.weights = q, tuple(weights)
        if labels is None:
            labels = list(range(1,q+1))
        self.down = [sum(1<<i for i,v in enumerate(labels) if x%v==0) for x in labels]
        self.up = [sum(1<<i for i,v in enumerate(labels) if v%x==0) for x in labels]
        self.limit = F(sum(weights)+2)
        self.solve = cache(self._solve)

    def _solve(self, mask):
        if not mask:
            return F(0), ((F(0),0,F(0)),), ((F(0),0,F(0)),)
        left, right = [], []
        for i in range(self.q):
            if not mask >> i & 1:
                continue
            if (self.up[i]&mask).bit_count() == 1:
                gain = sum(w for j,w in enumerate(self.weights) if self.down[i]&mask&(1<<j))
                curve = self.solve(mask&~self.down[i])[2]
                left.append(tuple((l,a-1,b+gain) for l,a,b in curve))
            if (self.down[i]&mask).bit_count() == 1:
                curve = self.solve(mask&~self.up[i])[1]
                right.append(tuple((l,a+1,b) for l,a,b in curve))
        L, R = env(left, max, self.limit), env(right, min, self.limit)
        pts = sorted({self.limit, *(l for l,_,_ in L+R)})
        for lo,hi in zip(pts,pts[1:]):
            a,b = line(L,lo); g,h = line(R,lo)
            if a*lo+b == g*lo+h:
                t = lo
            elif a*hi+b <= g*hi+h:
                t = F(h-b,a-g)
            else:
                continue
            m = a*t+b
            assert t <= hi and g*t+h == m
            return m, compact([*(s for s in L if s[0]<t),(t,0,m)]), \
                compact([*(s for s in R if s[0]<t),(t,0,m)])
        raise AssertionError


def num_mask(xs):
    return sum(1<<(x-1) for x in xs)


def vals(q, T, base, x=9, y=12):
    th = Thermo(q, T)
    return tuple(th.solve(num_mask(base|s))[0] for s in [set(),{x},{y},{x,y}])


def primes(q):
    return [p for p in range(2,q+1) if all(p%d for d in range(2,isqrt(p)+1))]


class Core:
    def __init__(self,n,y,thresh):
        self.n, self.y = n,y
        self.ds = [num_mask([d for d in range(2,y+1) if j%d==0]) for j in range(2,y+1)]
        self.us = [num_mask([d for d in range(2,y+1) if d%j==0]) for j in range(2,y+1)]
        self.core = num_mask(range(2,y+1))
        bins = {}
        for p in primes(n):
            q = n//p
            if p*p <= n or p*y <= n:
                continue
            cut = thresh//p
            bins[q,cut] = bins.get((q,cut),0)+1
        self.fib = [(cnt, (1<<q)-1, Thermo(q, [int(i>cut) for i in range(1,q+1)]))
                    for (q,cut),cnt in bins.items()]
        self.phi = cache(self._phi)
        self.fun = cache(self._fun)
        self.shapes = {}
        ls = {1}
        for j in range(2,y+1):
            ls |= {lcm(d,j) for d in ls if lcm(d,j)<=n}
        for d in ls:
            mask = num_mask([i for i in range(2,y+1) if d%i==0])
            self.shapes[mask] = d

    def _phi(self, D):
        return sum(cnt*th.solve((D|1)&mask)[0] for cnt,mask,th in self.fib)

    def _fun(self, D, U, P, policy="optimal"):
        live = self.core&~(D|U)
        if not live:
            return self.phi(D)
        if P:
            ms = {m&live for m in self.shapes if not m&U}
            return max(self.fun(D|m,U,False,policy) for m in ms)
        mins = [u for d,u in zip(self.ds,self.us)
                if (d&live).bit_count()==1 and u&live&(d&live)]
        if policy=="ascending":
            mins = mins[:1]
        if policy=="mean-greedy":
            mins = [min(mins,key=lambda u:self.phi(self.core&~(U|u)))]
        return min(self.fun(D,U|u,True,policy) for u in mins)


if __name__ == "__main__":
    examples = [(16, 8, {1,2,3,4,5,6,8,10,15,16}),
                (16, 0, {1,2,3,4,6,8,16})]
    for q,cut,s in examples:
        v = vals(q,[int(j>cut) for j in range(1,q+1)],s)
        assert v[0]+v[3]-v[1]-v[2] == F(1,8)
        print(f"q={q} cut={cut} downset means {tuple(str(x) for x in v)}; synergy +1/8")
    for n,y in [(101,7),(257,10),(509,13),(997,16)]:
        c = Core(n,y,0)
        p,s = c.fun(0,0,True),c.fun(0,0,False)
        print(f"n={n}, Y={y}: relaxed freeze Phi initial full={c.phi(c.core)}, "
              f"P/S-start envelopes={p}, {s}; {c.fun.cache_info().currsize} states")
        print("P-first S-policy checks:",[(label,str(c.fun(0,0,True,label)))
              for label in ["ascending","mean-greedy"]])
    A = {1,2,3,4,6,8,16}
    model = Core(997,17,0)
    ph = tuple(model.phi(num_mask(A|ext)&~1) for ext in [set(),{9},{12},{9,12}])
    assert ph[3]+ph[0]-ph[1]-ph[2] == F(1,4)
    traces = [
        [592,5,534,7,499,9,503,11,509,12,521,13,523,17],
        [592,5,531,7,534,11,499,12,503,13,509,17],
        [592,5,516,7,499,9,503,11,509,13,521,17],
        [592,5,516,7,531,11,499,13,503,17],
    ]
    for extra,moves in zip([set(),{9},{12},{9,12}],traces):
        D,U = set(),set()
        for i,z in enumerate(moves):
            live = set(range(2,998))-D-U
            assert z in live
            if i%2 == 0:
                assert all(y==z or y%z for y in live)
                D.update(y for y in live if z%y==0)
            else:
                assert z<=17 and all(y==z or z%y for y in live)
                U.update(y for y in live if y%z==0)
        assert not (set(range(2,18))-D-U)
        assert (D&set(range(2,18))) == (A|extra)-{1}
    print("actual large-prime fiber sum, N=997, Y=17: four Phi values", tuple(str(x) for x in ph))
    for rows in range(1,5):
        small, large = [2,3], [101,103,107,109][:rows]
        trep = [a*b for a in small for b in large]
        base = [1]+small+large+trep
        labels = base+[6]
        th = Thermo(len(labels), [int(j in trep) for j in labels], labels)
        both = tuple(th.solve((1<<(len(base)+j))-1)[0] for j in [0,1])
        assert abs(both[0]-5*F(rows,16)) <= 6 and abs(both[1]-3*F(rows,8)) <= 6
    hi = [h for h in primes(500000) if 6*h > 500000 and 5*h <= 500000][:512]
    assert len(hi)==512 and all(500000 < (3*h)*2 and 5*h <= 500000 < 15*h for h in hi)
    print("512 actual odd prime rows in Q=500000: saving >=20 for upper-half tags, >=11 unweighted")
