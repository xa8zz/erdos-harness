"""One optional ordinary/dimer node on an actual integer divisibility board.

This falsifies routing and window claims, not an asymptotic lower bound.
"""

from collections import Counter
from itertools import product
from math import floor, log, prod

from check_overlap import OverlapBoard, OverlapNode
from check_rankfree import subsets


class Guard:
    def __init__(self, b, label=None):
        self.b, self.label, self.closed = b, label, set()
        self.base = () if label is None else (label,)
        self.cells = {}
        for t in b.ext[self.base]:
            macro = b.bin_of[t[-1]] in b.macro_bins
            if label is not None and not macro:
                continue
            lower = t[:-2] if macro else t[:-1]
            for u in subsets(lower):
                for key in self.keys(u):
                    self.cells.setdefault(key, set()).add(u[0])
        self.queue = sorted(self.cells, key=lambda key: (
            max(len(b.ext[(p,)+key[0]+self.base]) for p in self.cells[key]), key))

    def keys(self, u):
        b = self.b
        i = b.bin_of[u[0]]
        group = b.bins[i]
        top, fixed = log(group[-1]), prod(u[1:]+self.base)
        width = floor((log(b.n)-log(fixed)-b.reserve)/top)
        stride = floor(log(b.n)/(1.61*top))+1
        j = group.index(u[0])
        if width <= 0:
            return ()
        ks = []
        for m in range(max(0,j//stride-2),j//stride+1):
            offsets = (0, stride//2) if self.base and stride >= 2 else (0,)
            for c,delta in enumerate(offsets):
                start = m*stride+delta
                if start <= j < start+width:
                    ks.append((u[1:], i, 2*m+c if self.base else m))
        return ks

    def step(self):
        b = self.b
        while self.queue:
            key = self.queue.pop()
            self.closed.add(key)
            fixed = key[0]+self.base
            ps = sorted(p for p in self.cells[key] if b.positive((p,)+fixed))
            if ps:
                z = b.claim(tuple(ps)+fixed, len(fixed)+1, key[2]%2)
                b.stats["label_guard" if self.base else "shared_guard"] += 1
                if z is not None:
                    return z
        return None

    def receive(self, groups):
        if not groups or not self.queue:
            return
        low, high = groups[0], tuple(ps[0] for ps in groups[1:])
        if any(len(ps) > 1 for ps in groups[1:]):
            return
        keys = set.intersection(*(set(self.keys((p,)+high)) for p in low))
        if any(k in self.cells and k not in self.closed for k in keys):
            self.b.forbidden.add((low[0],)+high+self.base)
            self.b.stats["guard_bans"] += 1


class MixedRoot:
    def __init__(self, b):
        self.b, self.phase = b, "open"
        self.common = Guard(b)
        self.virgin = {p for t in b.targets for p in t if b.bin_of[p] in b.macro_bins}
        self.openlabels, self.edges, self.pre_spoiled = set(), set(), set()
        self.mates = {}
        for i in b.macro_bins:
            group = b.bins[i]
            for a,c in zip(group[::2],group[1::2]):
                self.mates[a], self.mates[c] = c,a
        self.guards, self.children = {}, {}
        self.virginkids = set()
        self.forced = None

    def pair(self, p):
        m = self.mates.get(p)
        if m in self.virgin and tuple(sorted((p,m))) not in self.edges:
            return tuple(sorted((p,m)))
        return (p,)

    def step(self):
        b = self.b
        if self.phase == "open":
            self.phase = "shared"
            z = b.claim((), 0)
            if z is not None:
                return z
        if self.phase == "shared":
            z = self.common.step()
            if z is not None:
                return z
            self.phase = "labels"
        while self.phase == "labels":
            if self.forced is not None or (not self.virgin and self.guards):
                p = self.forced if self.forced is not None else next(iter(self.guards))
                self.forced = None
                z = self.guards[p].step()
                if z is not None:
                    return z
                del self.guards[p]
            elif self.virgin:
                choices = {self.pair(p) for p in self.virgin}
                def bank(pair):
                    ws = sorted((len(b.ext[(p,)]) for p in pair),reverse=True)
                    return 2*ws[0]+(ws[1] if len(ws)>1 else 0)
                pair = max(choices,key=lambda x:(bank(x),x))
                self.virgin.difference_update(pair)
                pair = tuple(p for p in pair if b.positive((p,)))
                if not pair:
                    continue
                self.openlabels.update(pair)
                for p in pair:
                    self.guards[p] = Guard(b,p)
                b.stats["double_opener" if len(pair)==2 else "single_opener"] += 1
                z = b.claim(pair,1)
                if z is not None:
                    return z
            else:
                self.phase = "children"
                self.virginkids = {t[-2:] if b.bin_of[t[-1]] in b.macro_bins else (t[-1],)
                                   for t in b.targets}
                self.virginkids = {c for c in self.virginkids if c not in self.pre_spoiled
                                   and (len(c)==1 or set(c)<=self.openlabels) and b.positive(c)}
        while self.virginkids or self.children:
            if self.forced is not None:
                c, self.forced = self.forced,None
            elif self.virginkids:
                c = max(self.virginkids,key=lambda v:(len(b.ext[v]),v))
                self.virginkids.remove(c)
                self.children[c] = OverlapNode(b,c)
                b.stats["ordinary_root" if len(c)==1 else "dimer_root"] += 1
            else:
                c = next(iter(self.children))
            child = self.children[c]
            z = child.step()
            if child.ended:
                del self.children[c]
            if z is not None:
                return z
        return None

    def receive(self, ys):
        if not ys:
            return
        b = self.b
        ordinary = [p for i,ps in ys.items() if i in b.ordinary_bins for p in ps]
        macro = [p for i,ps in ys.items() if i in b.macro_bins for p in ps]
        lower = [ps for i,ps in sorted(ys.items()) if i not in b.macro_bins|b.ordinary_bins]
        if ordinary and macro:
            return
        child = None
        if ordinary:
            if len(ordinary)==1:
                child = (ordinary[0],)
        elif macro:
            if len(macro)==2 and b.bin_of[macro[0]]!=b.bin_of[macro[1]]:
                child = tuple(sorted(macro))
            elif self.phase != "children" and len(macro)==1:
                p = macro[0]
                if p in self.virgin:
                    self.virgin.remove(p)
                elif p in self.guards:
                    self.forced = p
                    self.guards[p].receive(lower)
                return
            elif len(macro)==2 and self.phase != "children":
                edge = tuple(sorted(macro))
                if self.mates.get(edge[0])==edge[1] and set(edge)<=self.virgin:
                    self.edges.add(edge)
                return
        elif self.phase in ("open","shared"):
            self.common.receive(lower)
            return
        if child is not None:
            if self.phase != "children":
                self.pre_spoiled.add(child)
            elif child in self.virginkids:
                self.virginkids.remove(child)
            elif child in self.children:
                self.forced = child
                self.children[child].receive(ys)


class Game(OverlapBoard):
    def __init__(self, n, bins, ts, seed, first, mode):
        self.macro_bins, self.ordinary_bins = {2,3},{4}
        super().__init__(n,bins,ts,seed,first,mode,None)

    def node(self,suffix):
        return OverlapNode(self,suffix) if suffix else MixedRoot(self)


def run():
    from sympy import nextprime
    def ps(start,n):
        out = []
        for _ in range(n):
            start = int(nextprime(start))
            out.append(start)
        return tuple(out)
    p = ps(2**16,10)
    low = ps(2**110,6)
    b, c = ps(2**520,8), ps(2**524,8)
    n = (5*p[0]*b[0]*c[0])//4
    high = ps(4*n//(5*p[0]*low[0]),5)
    bins = [p,low,b,c,high]
    ts = [t for parts in ((p,low,high),(p,b,c)) for t in product(*parts) if n//2 < prod(t) <= n]
    total = Counter()
    for i,mode in enumerate(("passes","quiet","mixed","quiet","mixed","quiet","mixed","quiet")):
        board = Game(n,bins,ts,872+i,None if i%2==0 else 2,mode)
        total.update(board.run())
    expect = ("double_opener","shared_guard","label_guard","ordinary_root","dimer_root","exact")
    assert all(total[k] for k in expect)
    return len(ts),dict(sorted(total.items()))


if __name__ == "__main__":
    n, stats = run()
    print(f"8 optional-dimer integer schedules on {n} distinct targets: {stats}")
