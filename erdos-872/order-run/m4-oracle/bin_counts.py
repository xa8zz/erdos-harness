"""Exact cardinalities, not game lengths, via the labelled-bin Euler product."""
from bisect import bisect_right
from math import isqrt,log
from pathlib import Path
import csv

def primes(n):
    s=bytearray([1])*(n+1);s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]:s[i*i::i]=bytes((n-i*i)//i+1)
    return [i for i in range(2,n+1) if s[i]]

def count(n,m,ps):
    counts=[0];pos=0
    for i in range(1,m+1):
        hi=n;lo=1;x=n**i
        while lo<hi:
            j=(1+lo+hi)//2
            if j**m<=x:lo=j
            else:hi=j-1
        end=bisect_right(ps,lo);counts.append(end-pos);pos=end
    gamma=[0]*(m+1);a=[1]
    for i in range(1,m+1):
        for r in range(i,m+1,i):gamma[r]+=i*counts[i]
    for i in range(1,m+1):
        v=sum(gamma[r]*a[i-r] for r in range(1,i+1))
        assert v%i==0;a.append(v//i)
    return sum(a)-1,counts[m],sum(counts)

if __name__=="__main__":
    base=Path(__file__).resolve().parent
    ps=primes(10**7)
    for row in csv.DictReader(open(base/"simplex-values.csv")):
        if row["model"]=="real" and row["exact_small"]=="0" and row["shape"]=="powers":
            assert count(int(row["spec"]),int(row["M"]),ps)[0]==int(row["size"])
    print("n,M,vertices,top_bin_isolates,prime_vertices,nonprime_vertices,vertices_by_prime_count")
    for n in [100,1000,10000,100000,1000000,10000000]:
        for m in [1,2,3,4,6,8,12,16,24,32,64,128]:
            v,i,p=count(n,m,ps)
            print(f"{n},{m},{v},{i},{p},{v-p},{v/p:.8f}")
