from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations,combinations_with_replacement
from math import prod
from nominal_core import sieve


def greedy(counts,p):
    bank=counts.get(0,0);score=0
    for k,t in sorted(counts.items(),reverse=True):
        if k==0:continue
        got=(t+int(p))//2
        score+=2*got;bank+=(k-1)*got
        if t%2:p=not p
    return score+(bank+int(p))//2


def mean(counts):
    return F(counts.get(0,0),2)+sum(F(k+3,4)*v for k,v in counts.items()if k)


def grouped(n,y,primes,A):
    stop=n;ans=Counter()
    for q in range(1,y+1):
        lo=max(n//(q+1),n//y)
        cnt=bisect_right(primes,stop)-bisect_right(primes,lo)
        if cnt:ans[sum(r<=q for r in A)]+=cnt
        stop=lo
    return ans


@cache
def exhaustive(stars,b,p):
    if not stars:return (b+int(p))//2
    options=[]
    if b:options.append(int(p)+exhaustive(stars,b-1,not p))
    for i,k in enumerate(stars):
        left=stars[:i]+stars[i+1:]
        options.append((2 if p else 0)+exhaustive(left,b+(k-1 if p else 0),not p))
    return (max if p else min)(options)


def main():
    checks=0
    for t in range(7):
        for s in combinations_with_replacement(range(1,7),t):
            for b in range(4):
                c=Counter(s);c[0]=b
                for p in (False,True):
                    assert exhaustive(s,b,p)==greedy(c,p);checks+=1
    n=10**7;y=12;primes=sieve(n);core=(3,5,7,11);phi={};values={}
    for t in range(len(core)+1):
        for A in combinations(core,t):
            c=grouped(n,y,primes,A);phi[A]=mean(c);values[A]=greedy(c,False)
            print(",".join(map(str,A)) or "-",sorted(c.items()),phi[A],greedy(c,True),values[A])
    def drop(A,q):return tuple(x for x in A if x!=q)
    for A in (core,drop(core,3)):
        assert y<prod(A)<=n
        gap=min(phi[A]-phi[drop(A,q)]for q in A)
        print("worst single missed vaccination gap",A,gap)
        assert gap>5+2*F(7,4)
    assert all(values[drop(core,q)]>values[drop(core,3)] for q in core if q!=3)
    assert phi[core]-5-F(7,4)>values[drop(core,3)]
    print("T cardinality",sum((k+1)*c for k,c in grouped(n,y,primes,core).items()))
    print("10M exact satellite minimax for P and S",values[core],values[drop(core,3)],"standalone checks",checks)


if __name__=="__main__":main()
