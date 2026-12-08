"""Exact rational Milnor thermographs for a nonnegatively weighted endpoint poset."""
from fractions import Fraction as F
from functools import cache
import sys

ZERO=((F(0),F(0),0),)


def bits(m):
    while m:
        b=m&-m;yield b.bit_length()-1;m-=b


def line(curve,t):
    for x,b,k in reversed(curve):
        if x<=t:return b,k
    raise AssertionError(t)


def shift(curve,amount):
    return tuple((x,b+amount,k) for x,b,k in curve)


def join(L,R):
    knots=sorted({x for c,_,_ in L+R for x,_,_ in c});left=[];right=[]
    def emit(out,x,b,k):
        if out and out[-1][0]==x:out.pop()
        if not out or out[-1][1:]!=(b,k):out.append((x,b,k))
    def lines(candidates,t,fun):
        d={}
        for curve,amount,tax in candidates:
            b,k=line(curve,t);k+=tax;b+=amount
            d[k]=fun(d[k],b) if k in d else b
        return list((b,k) for k,b in d.items())
    def freeze(t,score):
        emit(left,t,score,0);emit(right,t,score,0)
        return tuple(left),tuple(right),t,score
    for k,a in enumerate(knots):
        hi=knots[k+1] if k+1<len(knots) else None
        lns=lines(L,a,max);rns=lines(R,a,min)
        cuts={a}
        for opts in (lns,rns):
            assert len(opts)<=2
            if len(opts)==2:
                (b,s),(c,t)=opts;x=F(c-b,s-t)
                if a<x and (hi is None or x<hi):cuts.add(x)
        cuts=sorted(cuts)
        for j,x in enumerate(cuts):
            z=cuts[j+1] if j+1<len(cuts) else hi
            sample=x+1 if z is None else (x+z)/2
            b,s=max(lns,key=lambda e:e[0]+e[1]*sample)
            c,t=min(rns,key=lambda e:e[0]+e[1]*sample)
            lx,rx=b+s*x,c+t*x
            assert lx>=rx,(x,lx,rx)
            if lx==rx:return freeze(x,lx)
            emit(left,x,b,s);emit(right,x,c,t)
            if s<t:
                meet=F(b-c,t-s)
                if z is None or meet<=z:return freeze(meet,b+s*meet)
    raise AssertionError("scaffolds never meet")


class Mean:
    def __init__(self,n,unit_from=1):
        self.n=n;self.w=[int(i+1>=unit_from) for i in range(n)]
        self.down=[sum(1<<j for j in range(i+1) if (i+1)%(j+1)==0) for i in range(n)]
        self.up=[sum(1<<j for j in range(i,n,i+1)) for i in range(n)]
        self.nb=[x|y for x,y in zip(self.down,self.up)]
        self.core_weight=sum(1<<i for i,w in enumerate(self.w) if w)
    def weight(self,m):return (m&self.core_weight).bit_count()
    def pair_cliques(self,m):
        work=m;new=m;pending={};bank=0
        while work:
            i=(work&-work).bit_length()-1
            c=self.nb[i]&m;work^=1<<i
            if any(self.nb[j]&m!=c for j in bits(c)):continue
            work&=~c;w=self.weight(c)
            if w in pending:
                new&=~(c|pending.pop(w));bank+=w
            else:pending[w]=c
        return new,bank
    @cache
    def get(self,m):
        if not m:return ZERO,ZERO,F(0),F(0)
        new,bank=self.pair_cliques(m)
        if new!=m:
            l,r,t,v=self.get(new)
            return shift(l,bank),shift(r,bank),t,v+bank
        L=[];R=[]
        for i in bits(m):
            b=1<<i
            if self.up[i]&m==b:
                d=self.down[i]&m
                _,r,_,_=self.get(m^d)
                L.append((r,self.weight(d),-1))
            if self.down[i]&m==b:
                h=self.up[i]&m
                l,_,_,_=self.get(m^h)
                R.append((l,0,1))
        return join(L,R)


def run(N,cut,mode):
    oracle=Mean(N,cut)
    if mode=="roots":
        print("q,mask,count,left,right,temperature,mean",flush=True)
        masks=[(q,(1<<q)-1) for q in range(1,N+1)]
    else:
        print("q,mask,count,left,right,temperature,mean",flush=True)
        masks=((N,m)for m in range(1,1<<N,2)if all(oracle.down[i]&m==oracle.down[i] for i in bits(m)))
    for q,m in masks:
        left,right,t,mean=oracle.get(m)
        print(q,hex(m),m.bit_count(),left[0][1],right[0][1],t,mean,sep=",",flush=True)
    print(oracle.get.cache_info(),file=sys.stderr)


if __name__=="__main__":
    run(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 1,sys.argv[3] if len(sys.argv)>3 else "roots")
