from itertools import combinations
from math import prod


def sieve(n):
    factors=[[] for _ in range(n+1)]
    for p in range(2,n+1):
        if not factors[p]:
            for x in range(p,n+1,p):
                factors[x].append(p)
    return [tuple(reversed(f)) for f in factors]


def root(n,fs):
    if fs and fs[0]**2>n:return fs[:1]
    if len(fs)>1 and fs[0]*fs[1]**2>n:return fs[:2]
    return ()


def subsets(fs):
    for i in range(len(fs)+1):yield from combinations(fs,i)


def check(n):
    f=sieve(n);primes=[a for a in range(2,n+1) if f[a]==(a,)]
    modeled={r for x in range(2,n+1) if (r:=root(n,f[x])) and
             (len(r)==1 or r[0].bit_length()!=r[1].bit_length())}
    tests=aliases=0
    for x in range(2,n+1):
        rs={r for d in subsets(f[x]) if (r:=root(n,d))}
        assert (not rs and not root(n,f[x])) or rs=={root(n,f[x])}
        if not rs:continue
        r=rs.pop()
        for d in subsets(f[x]):
            if not set(r).issubset(d):
                assert prod(d)*min(r)<=n<prod(r)*min(r)
                tests+=1
    for i,a in enumerate(primes):
        for b in primes[:i]:
            if a.bit_length()!=b.bit_length() or a*b>n:continue
            for fixed in range(1,n//(a*b)+1):
                if fixed%a==0 or fixed%b==0:continue
                y=root(n,f[fixed*a*b])
                if y not in modeled:continue
                assert root(n,f[fixed*a])==y or root(n,f[fixed*b])==y
                aliases+=1
    return tests,aliases


if __name__=="__main__":
    for n in [256,1024,6000]:
        print(n,"missing-root cost gaps and off-target carrier checks:",*check(n))
