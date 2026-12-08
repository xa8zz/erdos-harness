"""Exact Lehmer prime count, using only integer roots and a finite sieve."""
from bisect import bisect_right
from functools import cache
from math import isqrt
from root import primes_through


def icbrt(x):
    lo, hi = 0, 1 << ((x.bit_length()+2)//3)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**3 <= x:
            lo = mid
        else:
            hi = mid
    return hi if hi**3 <= x else lo


class PrimeCount:
    def __init__(self,n):
        self.limit = max(100, isqrt(n)+1)
        self.primes = primes_through(self.limit)
        # First-six-prime wheel with prefix tables for phi(x,a).
        self.wheels = [(1, (0,))]
        product=1
        for a in range(1,7):
            product*=self.primes[a-1]
            residues=[0]*product
            for t in range(1,product):
                residues[t]=int(all(t%q for q in self.primes[:a]))
            total=0
            pref=[0]
            for v in residues[1:]:
                total+=v
                pref.append(total)
            self.wheels.append((product,tuple(pref)))

    @cache
    def phi(self,x,a):
        if a==0 or x==0:
            return x
        if a<=6:
            mod, pref=self.wheels[a]
            q,r=divmod(x,mod)
            return q*pref[-1]+pref[r]
        if a<=len(self.primes) and x<self.primes[a-1]:
            return 1
        if a<=len(self.primes) and x<=self.limit and x<self.primes[a-1]**2:
            return self.pi(x)-a+1
        return self.phi(x,a-1)-self.phi(x//self.primes[a-1],a-1)

    @cache
    def pi(self,x):
        if x<=self.limit:
            return bisect_right(self.primes,x)
        a=self.pi(isqrt(isqrt(x)))
        b=self.pi(isqrt(x))
        c=self.pi(icbrt(x))
        total=self.phi(x,a)+(b+a-2)*(b-a+1)//2
        for i in range(a,b):
            w=x//self.primes[i]
            total-=self.pi(w)
            if i<c:
                limit=self.pi(isqrt(w))
                for j in range(i,limit):
                    total-=self.pi(w//self.primes[j])-j
        return total


def build_large(n,b):
    if b < isqrt(n)//2:
        raise ValueError("large-N path is restricted to genuinely narrow rough cores")
    if b>=n:
        return [1], (), (), {}, 0
    pc=PrimeCount(n)
    primelist=pc.primes
    first=bisect_right(primelist,b)
    total=pc.pi(n)-pc.pi(b)
    pc.pi.cache_clear()
    pc.phi.cache_clear()
    if first>=len(primelist) or primelist[first]**2>n:
        return [1], (), (), {}, total
    ceiling=n//primelist[first]
    vals=primes_through(ceiling)
    from root import build
    core,low,high,groups,_=build(n,b,vals)
    # If the partner of the smallest prime does not fit, it too is pendant.
    nonpendant=len(low)+len(high)
    return core,low,high,groups,total-nonpendant


if __name__=='__main__':
    import sys
    n=int(sys.argv[1])
    pc=PrimeCount(n)
    print(pc.pi(n))
    print(pc.pi.cache_info(),pc.phi.cache_info())
