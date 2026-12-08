"""Independent integer-board stress test of A1 a7e133d; B=2 permits finite exhaustive attacks."""

from collections import Counter
from itertools import combinations,product
from math import prod,isqrt,lcm
from random import Random
import sys


def proth(count,offset):
    m=64
    a=2**62+offset|1
    ps=[]
    while len(ps)<count:
        p=a*2**m+1
        if any(pow(g,(p-1)//2,p)==p-1 for g in (3,5,7,11)):ps.append(p)
        a+=2
    return ps


class Test:
    def __init__(self,k,rng,trim,style=0,price_attack=False):
        self.rng=rng;self.k=k;self.c=Counter()
        self.parts=[[101,103,107,109,113,127,131,137][:2**(k-1)],
                    [1009,1013,1019,1021][:2**(k-2)]]
        if k==4:self.parts.append([100000007,100000037])
        self.parts.append(proth(3,0))
        for p in sum(self.parts[:-1],[]):
            assert all(p%d for d in range(2,isqrt(p)+1))
        self.n=prod(max(a) for a in self.parts)*trim//100
        self.targets=[frozenset(a) for a in product(*self.parts) if self.n//2<prod(a)<=self.n]
        self.cells={};self.tree={};self.dom={};self.opener={};self.weights={}
        self.attack=set(); self.build(())
        self.harmful_universe=self.attack.copy()
        self.junk=[x for x in range(139,1000) if all(x%j for j in range(2,isqrt(x)+1))]
        self.attack.update(self.junk)
        self.style=style;self.price_attack=price_attack;self.draft={};self.credit=Counter();self.local_attacks=Counter()
        self.free_used=set();self.unspent={a:[] for a in self.tree}
        self.prices={q:w*rng.randrange(1,13) for q,w in self.weights.items()}
        self.done=set(); self.spoiled=set();self.open={()};self.finished=set()
        self.forbid=set();self.history=[2**k];self.realP=[2**k];self.last=None
        cap=list(self.attack)
        for _ in range(300):
            a,b=rng.sample(cap,2);v=lcm(a,b)
            for x in (v,3*a,9*a,a*a):
                if 1<x<=self.n:self.attack.add(x)

    def build(self,alpha):
        k=self.k; h=k-len(alpha); self.tree[alpha]=[]
        self.weights[alpha]=sum(set(alpha)<=t for t in self.targets)
        if not h:return
        for size in range(1,h):
            for J in combinations(range(h-1),size):
                i=J[0];width=2**(h-1-i)
                for fixed in product(*(self.parts[j] for j in J[1:])):
                    fx=frozenset(alpha+fixed)
                    for lo in range(0,len(self.parts[i]),width):
                        vals=tuple(self.parts[i][lo:lo+width])
                        args=[(a,sum(fx|{a}<=t for t in self.targets)) for a in vals]
                        args=[(a,w) for a,w in args if w]
                        if not args:continue
                        key=(alpha,J,fixed,lo)
                        self.cells[key]=(alpha,fx,tuple(a for a,w in args),k-len(fx)-1,False)
                        self.tree[alpha].append((max(w for a,w in args)/4**i,key))
        self.rng.shuffle(self.tree[alpha]);self.tree[alpha].sort(key=lambda p:-p[0])
        if h:
            for a in self.parts[h-1]:
                child=(a,)+alpha
                key=(child,);self.opener[child]=key
                self.cells[key]=(child,frozenset(child),(),k-len(child),True)
                self.build(child)
        for key in [v for _,v in self.tree[alpha]]+[self.opener[(a,)+alpha] for a in self.parts[h-1]]:
            _,fx,aa,v,_=self.cells[key]
            odds=list(fx)+list(aa)
            if self.weights[self.cells[key][0]]:assert 2**v*prod(odds)<=self.n,("unfiltered carrier too large",key)
            ds=[2**e for e in range(v+1)]
            for p in odds:ds.extend([z*p for z in ds])
            self.attack.update(z for z in ds if 2<=z<=self.n)

    def value(self,key):
        al,fx,aa,tag,thin=self.cells[key]
        if key in self.done or any(len(q)<=len(al) and al[-len(q):]==q for q in self.spoiled):return 0
        if any(f<=fx for f in self.forbid) or not self.weights[al]:return 0
        if thin:return 2**tag*prod(fx)
        use=[p for p in aa if not any(f<=fx|{p} for f in self.forbid)]
        return 2**tag*prod(fx)*prod(use) if use else 0

    def try_cell(self,key):
        v=self.value(key);self.done.add(key)
        if not v:return None
        assert 2<=v<=self.n,("carrier size",self.n,v,key)
        assert not any(not m%v or not v%m for m in self.realP),("P carrier conflict",key,v,self.realP)
        if any(m%v==0 for m in self.history):
            self.c["virtual"]+=1;return None
        assert all(v%m for m in self.history),("S divisor before play",key,v,self.history)
        self.history.append(v);self.realP.append(v);self.c["P"]+=1
        if not self.cells[key][-1]:
            al=self.cells[key][0];self.credit[al]+=1
            self.unspent[al].append(next(w for w,key2 in self.tree[al] if key2==key))
        return v

    def next(self,al,prefer):
        h=self.k-len(al)
        if not h:self.finished.add(al);return None
        for _,key in self.tree[al]:
            if key not in self.done:
                v=self.try_cell(key)
                if v:return v
        ordered=[(p,)+al for p in self.parts[h-1]]
        if al not in self.draft:
            self.draft[al]={q:self.prices[q] for q in ordered if self.value(self.opener[q])}
        virgin=[q for q in ordered if q not in self.open and self.value(self.opener[q])]
        opened=[q for q in ordered if q in self.open and q not in self.finished]
        target=next((q for q in opened if prefer is not None and len(prefer)>=len(q) and prefer[-len(q):]==q),None)
        if target:
            v=self.next(target,prefer)
            if v:return v
        for q in sorted(virgin,key=lambda a:-self.prices[a]):
            self.open.add(q);v=self.try_cell(self.opener[q])
            if v:return v
        for q in ordered:
            if q in self.open and q not in self.finished:
                v=self.next(q,None)
                if v:return v
        self.finished.add(al);return None

    def route(self,y):
        if y not in self.harmful_universe:return None,None,None
        al=()
        while len(al)<self.k:
            h=self.k-len(al);hit=[p for p in self.parts[h-1] if y%p==0]
            if len(hit)>1:return None,None,None
            if hit:
                q=(hit[0],)+al
                if q not in self.open:
                    return q,None,al
                al=q;continue
            ids=[j for j in range(h-1) if any(y%p==0 for p in self.parts[j])]
            if not ids:return None,None,al
            i=ids[0];aa=[p for p in self.parts[i] if y%p==0]
            fixed=[]
            for j in ids[1:]:
                xs=[p for p in self.parts[j] if y%p==0]
                if len(xs)!=1:return None,None,al
                fixed.extend(xs)
            width=2**(h-1-i);bins={self.parts[i].index(p)//width for p in aa}
            if len(bins)!=1:return None,None,al
            key=(al,tuple(ids),tuple(fixed),bins.pop()*width)
            if key not in self.cells or key in self.done:return None,None,al
            return None,frozenset((*al,*fixed,min(aa))),al
        return None,None,al

    def run(self,exhaustive):
        while True:
            future={key:z for key in self.cells if (z:=self.value(key))}
            candidates=[y for y in self.attack if all(y%m and m%y for m in self.history)]
            if candidates:
                scored=[]
                for y in (candidates if exhaustive else self.rng.sample(candidates,min(65,len(candidates)))):
                    hits=[key for key,z in future.items() if z%y==0]
                    for a in self.draft:
                        owners=set()
                        for key in hits:
                            suffix=self.cells[key][0]
                            if len(suffix)>len(a) and (not a or suffix[-len(a):]==a):
                                owners.add(suffix[-len(a)-1])
                        assert len(owners)<=1,("multi-child",a,y,owners,self.history)
                    q,f,al=self.route(y)
                    had_q=q in self.spoiled;had_f=f in self.forbid
                    if q:self.spoiled.add(q)
                    if f:self.forbid.add(f)
                    for key in hits:
                        z=self.value(key)
                        assert not z or z%y,("unrouted divisor",y,key,z,q,f,al,self.history)
                    if q and not had_q:self.spoiled.remove(q)
                    if f and not had_f:self.forbid.remove(f)
                    price=0
                    if f:
                        i=next(j for j,part in enumerate(self.parts) if any(p in f for p in part))
                        old=next(p for p in self.parts[i] if p in f)
                        for p in self.parts[i]:
                            if y%p:continue
                            alt=(f-{old})|{p}
                            already=alt in self.forbid;self.forbid.add(alt)
                            for key in hits:
                                z=self.value(key);assert not z or z%y,("pivot choice",y,p,z)
                            if not already:
                                self.forbid.remove(alt)
                                cost=sum(alt<=t for t in self.targets)/4**i
                                if cost:
                                    assert ((self.unspent[al] and self.unspent[al][-1]>=cost) or
                                            (not self.unspent[al] and al not in self.free_used)),("charge alternative",y,alt,cost)
                                    self.c["alternative_prices"]+=1
                                    price=max(price,cost)
                    self.c["legal_reply_audits"]+=1;self.c["dangerous"]+=bool(hits)
                    re=sum(sum(y%p==0 for p in a)>1 for a in self.parts)
                    scored.append((y,len(hits),re,sum(y%z==0 for z in future.values()),price))
                mode=self.rng.randrange(4)
                if self.price_attack and any(e[4] for e in scored):mode=4
                if self.style>0 and self.c["S"]%self.style!=self.style-1:
                    y=next((j for j in self.junk if j in candidates),None) or self.rng.choice(scored)[0]
                elif mode==0:y=self.rng.choice(scored)[0]
                else:y=max(scored,key=lambda e:(e[mode],self.rng.random()))[0]
                q,f,al=self.route(y)
                if al is not None and al not in self.draft and (q or f):
                    self.local_attacks[al]+=1
                    assert self.local_attacks[al]<=self.credit[al]+1,("too many local attacks",al,self.history)
                if f and f not in self.forbid:
                    i=min(j for j,part in enumerate(self.parts) if any(p in f for p in part))
                    price=sum(f<=t for t in self.targets)/4**i
                    if price>0:
                        pool=self.unspent[al]
                        if pool:
                            assert price<=pool.pop(),("positive charge exceeds available priority",al,price)
                        else:
                            assert al not in self.free_used,("second opening price",al,price)
                            self.free_used.add(al)
                        self.c["skinny_prices"]+=1
                if q:self.spoiled.add(q)
                if f:self.forbid.add(f)
                self.history.append(y);self.c["S"]+=1
            else:al=None
            if not self.next((),al):break
        for al,weights in self.draft.items():
            opened=sum(v for q,v in weights.items() if q in self.open)
            assert 2*opened>=sum(weights.values()),("half draft",al,weights,self.open)
        self.c["draft_nodes"]+=len(self.draft)
        self.c["exact_targets"]+=sum(len(q)==self.k for q in self.open)
        return self.c


def batch64():
    rng=Random(64872)
    primes=[p for p in range(1009,2000) if all(p%d for d in range(2,isqrt(p)+1))][:64]
    q=2**1279-1
    s=4
    for _ in range(1277):s=(s*s-2)%q
    assert s==0
    n=q*primes[-1];cap=2*prod(primes)
    assert cap<n//2 and all(n//2<q*p<=n for p in primes)
    for j in range(4000):
        selected=rng.sample(primes,rng.randrange(1,65));y=(1+j%2)*prod(selected)
        assert y<=n and y%4 and 4%y
        forbid=rng.choice(selected);remain=[p for p in primes if p!=forbid];z=2*prod(remain)
        assert z%y and z<=n
        for p in remain:
            assert (p*q)%y and z%p==0
    print("B=64: 4000 actual subset attacks on a full tagged 64-prime batch",flush=True)


if __name__=="__main__":
    batch64()
    total=Counter()
    for k,reps in ((3,int(sys.argv[1]) if len(sys.argv)>1 else 20),(4,int(sys.argv[2]) if len(sys.argv)>2 else 5)):
        for seed in range(reps):
            t=Test(k,Random(872+seed),[79,85,92,100][seed%4],(0,2,4,8)[seed%4],"price" in sys.argv)
            total.update(t.run(k==3))
        print(k,reps,total,flush=True)
