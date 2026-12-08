from bisect import bisect_right
from fractions import Fraction as F
from math import floor,isqrt,log,prod
import csv
import sys


def sieve(n):
    mask=bytearray([1])*(n+1);mask[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if mask[p]:mask[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [i for i,x in enumerate(mask)if x]


def price(n,y,primes,D):
    if not y:return 0,F(0)
    roots=bisect_right(primes,n)-bisect_right(primes,n//y)
    costs=F(roots,2)
    for i,p in enumerate(sorted(D)):
        cnt=max(0,bisect_right(primes,n//p)-bisect_right(primes,n//y))
        costs+=F((2 if i==0 else 1)*cnt,4)
    return roots,costs


def run():
    Ns=[10**3,3*10**3,10**4,3*10**4,10**5,3*10**5,10**6,3*10**6,10**7]
    primes=sieve(max(Ns));out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(["n","B","Y","rough_core","product","untouched_roots","phi_P","best_S","phi_S"])
    for n in Ns:
        b=floor(log(log(n)));y=floor(n**.5/log(n)**2)
        ps=[p for p in primes[:bisect_right(primes,y)] if p>b]
        assert prod(ps)<=n and (len(ps)<2 or ps[0]*ps[1]>y)
        count,v=price(n,y,primes,ps)
        if not ps:o,q="-",v
        else:q,o=min((price(n,y,primes,[t for t in ps if t!=p])[1],p)for p in ps)
        out.writerow([n,b,y,";".join(map(str,ps)),prod(ps),count,v,o,q])


if __name__=="__main__":run()
