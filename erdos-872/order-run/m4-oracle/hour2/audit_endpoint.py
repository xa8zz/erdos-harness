from functools import cache
from fractions import Fraction as Q
from itertools import combinations,product
from math import log,lcm
from random import Random


def bits(m):
    while m:
        b=m&-m;yield b.bit_length()-1;m-=b


def orders(n,patterns):
    seen=set();pairs=list(combinations(range(n),2))
    for pat in patterns:
        ds=[1<<i for i in range(n)]
        for j in range(n):
            for i in range(j):
                if pat>>pairs.index((i,j))&1:ds[j]|=ds[i]
        sig=tuple(ds)
        if sig in seen:continue
        seen.add(sig)
        us=[sum(1<<j for j in range(n) if ds[j]>>i&1) for i in range(n)]
        yield ds,us


def check(n,ds,us,wt):
    full=(1<<n)-1
    @cache
    def v(d,u,s,end):
        rem=full&~(d|u)
        if not rem:return sum(wt[i] for i in bits(d))
        options=[]
        for i in bits(rem):
            b=1<<i
            if end and ((ds[i] if s else us[i])&rem)!=b:continue
            lo=ds[i]^b if s else ds[i];hi=us[i] if s else us[i]^b
            assert not ((d|lo)&(u|hi))
            options.append(v(d|lo,u|hi,not s,end))
        return (min if s else max)(options)
    checks=0
    for d in range(full+1):
        if any(ds[i]&~d for i in bits(d)):continue
        left=full^d;u=left
        while True:
            if not any(us[i]&~u for i in bits(u)):
                for s in (0,1):
                    x=v(d,u,s,False)
                    assert x==v(d,u,s,True)
                    assert v(d,u,False,False)>=v(d,u,True,False)
                    for i in bits(full^d^u):
                        b=1<<i
                        if not(ds[i]&~(d|b)):assert v(d|b,u,s,False)>=x
                        if not(us[i]&~(u|b)):assert v(d,u|b,s,False)<=x
                    checks+=1
            if not u:break
            u=(u-1)&left
    return checks


def posets():
    rng=Random(87231);checks=boards=0
    for n in range(1,8):
        q=n*(n-1)//2
        pats=range(1<<q) if n<=4 else [rng.getrandbits(q) for _ in range(20)]
        for d,u in orders(n,pats):
            weights=list(product((0,1),repeat=n)) if n<=4 else [[rng.randrange(5) for _ in range(n)]for _ in range(4)]
            for wt in weights:
                checks+=check(n,d,u,wt);boards+=1
    return boards,checks


def antichains(n):
    nums=list(range(2,n+1));full=(1<<len(nums))-1
    adj=[sum(1<<i for i,y in enumerate(nums) if x%y and y%x) for x in nums]
    def bk(r,p,x):
        if not (p|x):
            yield r;return
        pivot=max(bits(p|x),key=lambda i:(p&adj[i]).bit_count())
        for i in bits(p&~adj[pivot]):
            b=1<<i
            yield from bk(r|b,p&adj[i],x&adj[i])
            p^=b;x|=b
    return nums,bk(0,full,0)


def lengths(n):
    nums,A=antichains(n);K=log(n)**2;t={i for i in nums if i*K>n}
    strict={x:{y for y in t if x!=y and x%y==0} for x in nums}
    dk={x:sum(x%d==0 for d in range(1,int(K)+1)) for x in nums}
    count=0
    for m in A:
        a={nums[i]for i in bits(m)};base=len(set().union(*(strict[i] for i in a)));ell=len(a)
        for p in (ell//2,(ell+1)//2):
            lo=base+max(0,p-len(a-t));hi=base+min(p,len(a&t))
            assert ell<=2*lo+2*n/K+1 and hi<=sum(dk[i]for i in a)
            count+=1
    return count


def moments():
    checks=0
    for n,K,r in product([10,31,100,277],[2,3,5,8],[1,2,3]):
        lhs=sum(sum(x%d==0 for d in range(1,K+1))**r for x in range(1,n+1))
        rhs=n*sum((Q(1,lcm(*ds)) for ds in product(range(1,K+1),repeat=r)),Q())
        assert lhs<=rhs;checks+=1
    return checks


if __name__=="__main__":
    print("independent weighted posets/states",posets(),flush=True)
    print("both-starter saturated antichain path bounds",sum(lengths(n) for n in range(2,46)),flush=True)
    print("independent exact divisor-moment samples",moments())
