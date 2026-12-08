from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from random import Random


def bits(s):
    while s:
        u = s & -s
        yield u.bit_length() - 1
        s ^= u


@lru_cache(None)
def lattice(n):
    ds = [0] * (n + 1)
    us = [0] * (n + 1)
    for q in range(1, n + 1):
        for j in range(q, n + 1, q):
            ds[j] |= 1 << q
            us[q] |= 1 << j
    return ds, us


@lru_cache(None)
def structure(n):
    ds, us = lattice(n)
    rough = {
        j for j in range(2, n + 1)
        if min(bits(ds[j] & ~2)) * j > n
    }
    roots = [r for r in sorted(rough)
             if all(d not in rough for d in bits(ds[r] ^ 1 << r))]
    owners = [0] * (n + 1)
    for r in roots:
        for j in bits(us[r]):
            assert owners[j] == 0
            owners[j] = r
    return tuple(roots), owners


def geometry(n):
    ds, us = lattice(n)
    roots, owner = structure(n)
    counted = Counter()
    for x in range(1, n + 1):
        r = owner[x]
        if r == 0:
            continue
        for d in bits(ds[x] & ~2):
            if owner[d]:
                assert owner[d] == r
                continue
            g = gcd(r, d)
            m, z = r // g, d // g
            assert m > 1 and m*r > n and d*m <= n
            assert d < r and n*d*d < d*z*r*r and d*z*r <= n*d
            if r*r < n*d:
                assert ds[m].bit_count() == 2
                counted['prime-gap'] += 1
            counted['triples'] += 1
            if d*d > n:
                counted['above-sqrt triples'] += 1
    return counted


@lru_cache(None)
def leaves(n, depth):
    if depth == 0:
        return (1,)
    return tuple(r*t for r in structure(n)[0] for t in leaves(n//r, depth-1))


class Worker:
    def __init__(self, n, depth, seed):
        self.n = n
        self.rng = rng = Random(seed)
        self.ds, self.us = ds, us = lattice(n)
        self.roots, self.owner = roots, owner = structure(n)
        cut = 2*n//3
        l = 1
        self.bands = []
        self.range = []
        self.phase = {}
        self.cost = {}
        while l < cut:
            h = min(cut, (3*l+1)//2)
            while h*h >= n*l:
                h -= 1
            if h <= l:
                break
            exterior = {d for d in range(l+1, h+1) if not owner[d]
                        and all(d%(j*j) for j in range(2,isqrt(d)+1))
                        and all(not (n*l*l < d*z*h*h <= n*h*h)
                                for z in bits(ds[d]))}
            curs = exterior | {r for r in roots if l < r <= h}
            mask = sum(1 << d for d in curs)
            norm = max((sum(d for d in bits(ds[x]&mask) if d in exterior)
                        for x in range(1,n+1)), default=0)
            for d in curs:
                self.cost[d] = F(d,norm) if d in exterior else F(1)
                self.phase[d] = len(self.bands)
            for x in range(1,n+1):
                assert sum(self.cost[d] for d in bits(ds[x]&mask)) <= 1
            self.range.append((l,h))
            self.bands.append(mask)
            l = h
        final = {r for r in roots if r > l}
        for r in final:
            self.cost[r]=F(1)
            self.phase[r]=len(self.bands)
        self.range.append((l,n))
        self.bands.append(sum(1 << d for d in final))
        self.tags = leaves(n,depth) if depth else tuple(
            t for t in range(n//2+1,n+1) if owner[t]
        )
        assert len(set(self.tags))==len(self.tags)
        cones=0
        for t in self.tags:
            assert not cones&us[t]
            cones|=us[t]
        slots={}
        for t in self.tags:
            by = [list(bits(mask&ds[t])) for mask in self.bands]
            r=owner[t]
            assert by[self.phase[r]] == [r]
            assert all(not br for br in by[self.phase[r]+1:])
            slots[t]=tuple(br[0] for br in by if len(br)==1)
        self.slots=slots
        self.w={t:F(rng.randrange(2*(n//t)+1),2) for t in self.tags}
        for d in self.cost:
            assert sum(self.w[t] for t in self.tags if t%d==0) <= n//d
        self.i=-1
        self.live=((1<<(n+1))-2)
        if seed%4:
            sample=rng.sample(range(1,n+1),rng.randrange(max(1,n//4),n+1))
            self.live=0
            for y in sample:self.live|=ds[y]
        self.active={}
        self.early={}
        self.prior=[]
        self.earned=F(0)
        self.unpaired=F(0)
        self.bank=F(0)
        self.stats=Counter()
        self.snapshot={}
        self.worker_left=0
        self.was_worker=False
        self.last_p=0
        self.last_r_repeat=False

    def potential(self):
        p=self.bank
        by=defaultdict(F)
        for t in self.tags:
            r=self.owner[t]
            if not (self.live>>t&1) or r in self.active or r in self.early:continue
            w=self.w[t]
            for d in self.slots[t]:
                j=self.phase[d]
                if j>self.i or j==self.i and self.live>>d&1:w/=1+self.cost[d]
            p+=w
            for d in self.slots[t]:
                if self.phase[d]==self.i and self.live>>d&1:by[d]+=w
        return p,by

    def select(self,y):
        assert self.live>>y&1
        self.live &= ~(self.ds[y]|self.us[y])

    def erasure(self):
        if not self.live:return
        if self.rng.random()<.14:
            y=self.rng.choice(list(bits(self.live)))
            old=self.potential()[0]
            self.live&=~self.us[y]
            assert self.potential()[0]<=old
            self.stats['erasure']+=1

    def local(self,who,x):
        r=self.owner[x]
        hist=self.active[r]
        old=self.snapshot[r]
        live=self.us[r] & self.live
        assert not (live&~old)
        for y in bits(old^live):
            assert not (self.us[y]&live)
        if who=='P':
            if 'S' not in hist:assert hist.count('P')<2
            else:assert hist[-1]=='S'
        if who=='S' and hist and hist[-1]=='S':
            hist.append('-')
            self.stats['inserted local pass']+=1
        hist.append(who)
        self.select(x)
        self.snapshot[r]=live&~(self.ds[x]|self.us[x])

    def normal(self,y):
        r=self.owner[y]
        assert r not in self.active and r not in self.early
        live=self.us[r]&self.live
        for t in bits(live):
            assert self.ds[t]&self.us[r]&~live==0
        self.bank+=sum(self.w[t] for t in self.tags if self.owner[t]==r and live>>t&1)
        self.active[r]=[]
        self.snapshot[r]=live
        self.local('P',y)
        self.stats['normal activation']+=1

    def advance(self):
        while self.i==-1 or self.i<len(self.bands) and not self.bands[self.i]&self.live:
            old,_=self.potential()
            self.i+=1
            fresh,cur=self.potential()
            prehit=set()
            raw=F(0)
            for t in self.tags:
                if not self.live>>t&1 or self.owner[t] in self.active or self.owner[t] in self.early:continue
                br=[d for d in self.slots[t] if self.phase[d]==self.i]
                if br and not self.live>>br[0]&1:
                    d=br[0]
                    prehit.add(d)
                    raw+=self.w[t]
                    assert any(y%d==0 and y!=d for y in self.prior)
            assert 0<=fresh-old<=raw
            if self.i<len(self.bands):
                l,h=self.range[self.i]
                assert fresh-old <= len(prehit)*self.n//(l+1)+1
                n_early=sum(self.phase[r]==self.i for r in self.early)
                assert n_early<=len(self.prior)
                assert sum(self.n//r for r in self.early if self.phase[r]==self.i)<=n_early*(self.n//(l+1))
            self.stats['released prior slots']+=len(prehit)
            self.unpaired+=fresh-old
            if self.i==len(self.bands):break

    def s(self):
        self.erasure()
        if not self.live:return
        r=self.owner[self.last_p]
        if self.last_r_repeat and self.us[r]&self.live:
            old=self.potential()[0]
            y=self.rng.choice(list(bits(self.us[r]&self.live)))
            self.local('S',y)
            assert self.potential()[0]<=old
            self.stats['compressed pair']+=1
            self.last_r_repeat=False
            return
        self.advance()
        old,cur=self.potential()
        self.was_worker=False
        if self.i<len(self.bands):
            candidates=list(bits(self.bands[self.i]&self.live))
            y=max(candidates,key=lambda d:cur[d])
            self.worker_left=cur[y]
            self.select(y)
            self.was_worker=True
            self.stats['worker choices']+=1
            if not self.owner[y] and y*y>self.n:self.stats['exterior S above sqrt']+=1
            assert old-self.potential()[0]>=self.worker_left
        else:
            cs=[r for r in self.active if self.us[r]&self.live]
            if cs:self.local('S',self.rng.choice(list(bits(self.us[self.rng.choice(cs)]&self.live))))
            else:
                y=self.rng.choice(list(bits(self.live)))
                assert self.owner[y] in self.early or not self.owner[y]
                self.select(y)
            self.worker_left=F(0)
            assert self.potential()[0]<=old
        self.last_r_repeat=False

    def p(self,opening=False):
        self.erasure()
        if not self.live:return
        if not opening and self.rng.random()<.075:
            self.last_p=0
            self.last_r_repeat=False
            self.stats['global pass']+=1
            return
        ys=list(bits(self.live))
        act=[y for y in ys if self.owner[y] in self.active]
        norm=[y for y in ys if self.owner[y] and self.owner[y] not in self.active and self.owner[y] not in self.early and self.phase[self.owner[y]]==self.i]
        y=self.rng.choice(act) if act and self.rng.random()<.65 else self.rng.choice(norm) if norm and self.rng.random()<.8 else self.rng.choice(ys)
        old,by=self.potential()
        r=self.owner[y]
        repeat=r in self.active
        self.last_r_repeat=repeat
        self.last_p=y
        if repeat:
            assert all(not self.ds[y]&self.bands[i]&self.live for i in range(self.i,len(self.bands)))
            self.local('P',y)
        elif r and r not in self.early:
            if opening or self.phase[r]>self.i:
                self.early[r]=self.i
                self.stats['premature']+=1
                self.select(y)
            else:
                assert self.phase[r]==self.i
                self.normal(y)
        else:self.select(y)
        delta=self.potential()[0]-old
        if repeat:
            assert delta<=0
        else:
            self.prior.append(y)
            if opening:assert delta<=0
            else:
                harmed=[d for d in by if y%d==0]
                assert sum(self.cost[d] for d in harmed)<=1
                assert delta<=sum(self.cost[d]*by[d] for d in harmed)
                assert delta<=self.worker_left

    def run(self):
        initial=self.potential()[0]
        opening=self.rng.randrange(3)
        self.stats['opening '+str(opening)]+=1
        for j in range(opening):self.p(opening=True)
        while self.live:
            self.s()
            if self.live:self.p()
        assert self.bank<=initial+self.unpaired
        return self.stats


if __name__=="__main__":
    g=Counter()
    for n in [*range(2,750),1000,2027,4920,7113,11512]:
        g.update(geometry(n))
    print('geometry', dict(g), flush=True)
    s=Counter()
    for n,reps in [(18,18),(35,40),(72,40),(121,35),(240,20),(400,15),(765,7)]:
        for seed in range(reps):
            s.update(Worker(n,seed%3,1000+seed).run())
    print('exact random schedule',dict(s))
