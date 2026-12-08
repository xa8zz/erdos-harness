from functools import cache
from math import isqrt,log
from random import Random


def bits(m):
    while m:
        b=m&-m;yield b.bit_length()-1;m-=b


def oracle(a,w):
    down=[sum(1<<j for j,y in enumerate(a) if x%y==0)for x in a]
    up=[sum(1<<j for j,y in enumerate(a) if y%x==0)for x in a]
    W=sum(1<<i for i,v in enumerate(w) if v)
    @cache
    def v(m,s):
        if not m:return 0
        if s:return min(v(m&~up[i],0) for i in bits(m) if (down[i]&m)==1<<i)
        return max((down[i]&m&W).bit_count()+v(m&~down[i],1) for i in bits(m) if (up[i]&m)==1<<i)
    return v,down,up


def small():
    check=prime=0
    for n in range(2,33):
        A=list(range(2,n+1));odd=[u for u in A if u%2];full=(1<<len(A))-1
        fun,down,up=oracle(A,[1]*len(A))
        rows=[fun(full&~up[i],0) for i in range(len(A)) if down[i]==1<<i]
        assert rows==sorted(rows) and rows[0]==fun(full,1)
        prime+=len(rows)
        fun.cache_clear()
        rng=Random(n)
        for w in [[1]*len(odd)]+([[rng.randrange(2) for _ in odd] for _ in range(3)] if n<=22 else []):
            wm=dict(zip(odd,w));a,_,_=oracle(A,[wm.get(u,0) for u in A]);b,_,_=oracle(odd,w)
            for s in (0,1):
                assert a(full,s)==b((1<<len(odd))-1,s)
                check+=1
            a.cache_clear();b.cache_clear()
    return prime,check


def images():
    tested=0
    for n in range(2,181):
        ps=[p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
        for p,q in zip(ps,ps[1:]):
            def swap(x):
                out=x
                while x%q==0:x//=q;out=out//q*p
                return out
            vals=[x for x in range(2,n+1) if x%p]
            im=set(map(swap,vals));assert len(im)==len(vals)
            assert all(x<=n and x%q and all(x%d or d in im for d in range(2,isqrt(x)+1))
                       for x in im)
            for y in im:
                for d in range(2,isqrt(y)+1):
                    if not y%d:assert d in im and y//d in im
            tested+=1
    return tested


def towers():
    checks=0
    for n in [100,1000,10000,100000]:
        B=int(n/log(n)**3)
        if not B:continue
        count=sum(1 for x in range(1,n+1) if x//(x&-x)<=B)
        rhs=B*(1+(log(n/B)+1)/log(2))
        assert count<=rhs
        for x in range(B+1,n+1,2):
            assert (n//x).bit_length()<=1+3*log(log(n))/log(2)+1e-12
            checks+=1
    return checks


if __name__=="__main__":
    prime,shadow=small()
    print("sorted initial prime values:",prime,"both-starter weighted odd-shadow comparisons:",shadow)
    print("monotone adjacent prime-swap downsets:",images(),"dyadic tower checks:",towers())
