"""Finite falsification tests for rank-free suffix drafting (no log-power inference)."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, floor, log, log2, prod
from random import Random


def subsets(items):
    for size in range(1, len(items) + 1):
        yield from combinations(items, size)


class Board:
    def __init__(self, n, bins, targets, seed=0, first=None, mode="mixed",
                 weights=None, headroom=.85, mixed_blocks=False, balanced_packets=False):
        self.n, self.bins, self.rng, self.mode = n, bins, Random(seed), mode
        self.weights, self.headroom = weights, headroom
        self.mixed_blocks = mixed_blocks
        self.balanced_packets = balanced_packets
        self.targets = tuple(sorted(set(targets)))
        self.k = len(self.targets[0])
        self.tag = next(p for p in (2, 3, 5, 7) if first is None or first % p)
        self.bin_of = {p: i for i, group in enumerate(bins) for p in group}
        assert self.tag not in self.bin_of
        assert len(self.bin_of) == sum(map(len, bins))
        assert all(n // 2 < prod(t) <= n and tuple(sorted(t)) == t and
                   len(set(self.bin_of[p] for p in t)) == self.k for t in self.targets)
        self.ext = defaultdict(list)
        self.at_suffix = defaultdict(list)
        for t in self.targets:
            self.ext[()].append(t)
            for s in subsets(t):
                self.ext[s].append(t)
            for h in range(self.k + 1):
                self.at_suffix[t[h:]].append(t)
        for a, ts in self.at_suffix.items():
            assert ts == self.ext[a], ("suffix ambiguity", a)
        self.catalog = set()
        self.forbidden = set()
        self.played = [] if first is None else [first]
        self.stats = Counter()
        self.root = self.node(())
        self.first = first

    def node(self, suffix):
        return Node(self, suffix)

    def legal(self, y):
        return 2 <= y <= self.n and all(z % y and y % z for z in self.played)

    def positive(self, s):
        return self.ext[s] and not any(all(p in s for p in f) for f in self.forbidden)

    def multiplier(self, size, color):
        return self.tag ** (self.k - size)

    def claim(self, raw, size, color=0):
        z = self.multiplier(size, color) * prod(raw)
        assert 2 <= z <= self.n, ("capacity", z, raw, self.n)
        assert not any(z != y and z % y == 0 for y in self.played), (
            "unhandled divisor", z, raw, self.played, self.forbidden)
        if any(y % z == 0 for y in self.played):
            self.stats["virtual"] += 1
            return None
        assert self.legal(z)
        self.played.append(z)
        self.stats["actual_P"] += 1
        return z

    def decode(self, y):
        if y is None:
            return None
        out, z, e = {}, y, 0
        while not z % self.tag:
            z //= self.tag
            e += 1
        for p, i in self.bin_of.items():
            if not z % p:
                out.setdefault(i, []).append(p)
                z //= p
        if z != 1 or not out or e > self.k - len(out):
            return None
        if any(len(ps) > 1 for i, ps in out.items() if i != min(out)):
            return None
        return out

    def attack(self):
        if self.mode == "passes" or self.rng.random() < (0.63 if self.mode == "quiet" else 0.05):
            return None
        pool = self.catalog
        if self.n <= 500:
            ys = [y for y in range(2, self.n + 1) if self.legal(y)]
        else:
            ys = [y for y in self.rng.sample(pool, min(80, len(pool))) if self.legal(y)]
        if not ys:
            return None
        if self.mode == "greedy" and self.rng.randrange(3):
            y = max(ys, key=lambda z: sum(prod(t) % z == 0 for t in self.targets))
        else:
            y = self.rng.choice(ys)
        self.played.append(y)
        self.stats["actual_S"] += 1
        return y

    def run(self):
        if self.n > 500:
            for s in list(self.ext):
                if not s:
                    continue
                i = self.bin_of[s[0]]
                for js in [(), *((p,) for p in self.bins[i] if p != s[0])]:
                    m = prod(s) * prod(js)
                    for z in (m, m*self.tag, m*self.tag**2, m*self.tag**3,
                              m*s[0], m*17):
                        if 2 <= z <= self.n:
                            self.catalog.add(z)
            self.catalog = sorted(self.catalog)
        if self.first is not None:
            self.root.receive(self.decode(self.first))
        while (z := self.root.step()) is not None:
            self.root.receive(self.decode(self.attack()))
        scored = set(self.played) & {prod(t) for t in self.targets}
        self.stats["exact"] = len(scored)
        return self.stats


class Node:
    def __init__(self, b, suffix):
        self.b, self.s = b, suffix
        self.h = h = b.k - len(suffix)
        ts = b.at_suffix[suffix]
        self.virgin = {t[h-1] for t in ts} if h else set()
        self.child_bins = {b.bin_of[p] for p in self.virgin}
        self.active, self.forced = {}, None
        self.opened = self.ended = False
        self.prephase = True
        self.closed = set()
        self.cells = {}
        for t in ts:
            assert not any(b.bin_of[p] in self.child_bins for p in t[:max(h-1, 0)])
            for u in subsets(t[:max(h-1, 0)]):
                for key in self.keys(u):
                    self.cells.setdefault(key, set()).add(u[0])
        self.prices = {}
        for key, ps in self.cells.items():
            vals = []
            for p in ps:
                e = (p,) + key[0] + suffix
                ranks = [t.index(p) for t in b.ext[e]]
                b.stats["ambiguous_cells"] += len(set(ranks)) > 1
                ws = [b.weights[t][i] if b.weights else Q(2, 5)**i
                      for t, i in zip(b.ext[e], ranks)]
                vals.append(sum((v / 2**(h-1-i) for i, v in zip(ranks, ws)), Q()))
            self.prices[key] = max(vals)
        self.queue = sorted(self.cells, key=lambda c: (self.prices[c], c))

    def key(self, u):
        group = self.b.bins[self.b.bin_of[u[0]]]
        if self.b.mixed_blocks or self.b.balanced_packets:
            k, tag = self.b.k, self.b.tag
            fixed = prod(u[1:] + self.s)
            bound = (log(self.b.n/fixed)-k*log(tag))/log(group[-1])
            if self.b.balanced_packets:
                idx, start = group.index(u[0]), 0
                for packet, length in enumerate((3, 4, max(1, len(group)-7))):
                    end = min(len(group), start+length)
                    if idx < end:
                        size, path, lo, hi = end-start, (), start, end
                        div = 1
                        while size > max(1, bound-1)*div and hi-lo > 1:
                            mid = (lo+hi)//2
                            if idx < mid:
                                hi, path = mid, path+(0,)
                            else:
                                lo, path = mid, path+(1,)
                            div *= 2
                        return (u[1:], self.b.bin_of[u[0]], (packet, path))
                    start = end
                raise AssertionError((group, idx))
            cap = max(1, floor(bound))
            cut = max(1, 4*len(group)//7)
            idx = group.index(u[0])
            if idx < cut:
                block = (0, idx//(1 << (cap.bit_length()-1)))
            else:
                bsize = 1 if cap < 3 else 3*(1 << ((cap//3).bit_length()-1))
                block = (1, (idx-cut)//bsize)
            return (u[1:], self.b.bin_of[u[0]], block)
        x = self.b.n / prod(self.s)
        cap = max(1, floor(self.b.headroom * log(x) / log(group[0])))
        bsize = 2 ** min(floor(log2(cap)), floor(log2(len(group))))
        return (u[1:], self.b.bin_of[u[0]], group.index(u[0]) // bsize)

    def keys(self, u):
        return (self.key(u),)

    def color(self, key):
        return 0

    def step(self):
        b = self.b
        if self.ended:
            return None
        if not self.opened:
            self.opened = True
            self.ended = not self.h
            z = b.claim(self.s, len(self.s))
            if z is not None or self.ended:
                return z
        while self.queue:
            key = self.queue.pop()
            self.closed.add(key)
            fixed = key[0] + self.s
            ps = tuple(sorted(p for p in self.cells[key] if b.positive((p,) + fixed)))
            if ps:
                z = b.claim(ps + fixed, len(fixed) + 1, self.color(key))
                b.stats["fat_claims"] += len(ps) > 1
                if b.mixed_blocks:
                    b.stats["triadic_sector" if key[2][0] else "dyadic_sector"] += 1
                if b.balanced_packets:
                    b.stats[f"balanced_packet_{key[2][0]}"] += 1
                if z is not None:
                    return z
        self.prephase = False
        while True:
            if self.forced is not None:
                p, self.forced = self.forced, None
            elif self.virgin:
                p = max(self.virgin, key=lambda a: (len(b.ext[(a,) + self.s]), a))
                self.virgin.remove(p)
                if not b.positive((p,) + self.s):
                    continue
                self.active[p] = b.node((p,) + self.s)
            elif self.active:
                p = next(iter(self.active))
            else:
                self.ended = True
                return None
            sub = self.active[p]
            z = sub.step()
            if sub.ended:
                del self.active[p]
            if z is not None:
                return z

    def receive(self, ys):
        if not ys or self.ended or not self.h:
            return
        b = self.b
        child = [p for i, ps in ys.items() if i in self.child_bins for p in ps]
        if child:
            if len(child) != 1:
                return
            p = child[0]
            if p in self.virgin:
                self.virgin.remove(p)
                b.stats["spoiled_pre" if self.prephase else "spoiled_draft"] += 1
            elif p in self.active:
                self.forced = p
                self.active[p].receive(ys)
                b.stats["routed"] += 1
            return
        if not self.prephase:
            return
        groups = [(i, ps) for i, ps in sorted(ys.items()) if i not in {b.bin_of[p] for p in self.s}]
        if not groups:
            return
        low, high = groups[0][1], tuple(ps[0] for _, ps in groups[1:])
        if any(len(ps) > 1 for _, ps in groups[1:]):
            return
        keys = set.intersection(*(set(self.keys((p,) + high)) for p in low))
        if any(key in self.cells and key not in self.closed for key in keys):
            e = (low[0],) + high + self.s
            b.forbidden.add(e)
            b.stats["compound_forbidden" if len(low) > 1 else "forbidden"] += 1


def arithmetic():
    lam, gap, c = Q(2, 5), 20, Q(5, 2)
    charge = c / (2 * (gap * lam - 1))
    assert charge == Q(5, 28) and (1 - charge) / 2 > lam
    for h in range(1, 65):
        cost = sum(Q(2**(d-1), 2**d) * c/gap**d * lam**(h-1-d)
                   for d in range(1, h))
        assert (lam**(h-1) - cost) / 2 >= lam**h
    rho = Q(1, 8)
    gain = float(rho)*(1+log(float(lam)*(0.996-float(rho)*log(gap))/float(rho)))
    assert gain > .21
    assert sum(Q(3)**j/factorial(j) for j in range(16)) > 20
    x = Q(17, 25)
    exp_upper = sum(x**j/factorial(j) for j in range(13)) + x**13/factorial(13)/(1-x/14)
    assert Q(2,5)*(Q(249,250)-Q(3,8))*8 > exp_upper
    for m, d, k in product(range(4, 15), range(1, 4), range(1, 5)):
        from math import comb
        actual = sum(all(b-a >= d for a, b in zip(t, t[1:])) for t in combinations(range(m), k))
        states = m-(d-1)*(k-1)
        predicted = comb(states, k) if states >= k else 0
        assert actual == predicted
    return charge, gain


def small_boards():
    for n in (45, 54, 72, 84, 96, 120):
        small = (3, 5, 7)
        big = (11, 13, 17, 19, 23, 29, 31, 37)
        bins = [(p,) for p in small + big]
        ts = [(p, q) for p, q in product(small, big) if n//2 < p*q <= n]
        for j in range(18):
            yield Board(n, bins, ts, j, None if j%2 == 0 else 7, ("mixed", "greedy", "passes")[j%3])


def variable_boards():
    from sympy import nextprime
    def primes(start, w):
        out = []
        for _ in range(w):
            start = int(nextprime(start))
            out.append(start)
        return tuple(out)
    lo = [primes(s, 2) for s in (100, 540, 4000, 40000)]
    x = 10**27
    q = primes(10**63, 6)
    top = {(i, j): primes(x//(lo[i][0]*lo[j][0]), 2) for i, j in combinations(range(len(lo)), 2)}
    bins = sorted(lo + list(top.values()), key=lambda a: a[0]) + [(p,) for p in q]
    n = 5 * x * q[-1] // 4
    ts = [(a, b, c, z) for (i, j), ps in top.items()
          for a, b, c, z in product(lo[i], lo[j], ps, q) if n//2 < a*b*c*z <= n]
    for j, mode in enumerate(("passes", "mixed", "quiet", "greedy")*2):
        yield Board(n, bins, ts, 872+j, (None, 2, 6, lo[0][0])[j%4], mode)


if __name__ == "__main__":
    c, beta = arithmetic()
    print(f"exact surcharge = {c}; Stirling gain = {beta:.9f} > .21")
    for label, boards in (("dense all-integer Shortener pool", small_boards()),
                          ("sparse variable-rank arithmetic", variable_boards())):
        counts, stats = 0, Counter()
        for board in boards:
            res = board.run()
            counts += 1
            stats.update(res)
        print(f"{label}: {counts} games; {dict(sorted(stats.items()))}")
        if label.startswith("sparse"):
            assert all(stats[k] > 0 for k in ("ambiguous_cells", "fat_claims", "routed", "compound_forbidden", "exact"))
