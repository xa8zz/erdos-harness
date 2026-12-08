from collections import Counter,defaultdict
from fractions import Fraction as F
from math import floor,isqrt,log,prod
from pathlib import Path
import csv
import sys
from satellite_exact import greedy,mean


def main(fname):
    records=defaultdict(dict)
    for row in csv.DictReader(Path(fname).open()):
        n,q,v=map(int,(row["n"],row["q"],row["pi_floor_n_q"]));records[n][q]=v
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(["n","B","T","primes","primorial","targets","P","S","min_phi_gap","max_exception_slack"])
    for n,P in sorted(records.items()):
        b=floor(log(log(n)))
        qs=[x for x in range(b+1,256)if all(x%i for i in range(2,isqrt(x)+1))]
        t=qs[0]*qs[1];A=tuple(x for x in qs if x<t)
        assert n//t>t and prod(A)<=n and len(A)>=3
        g=lambda q:P[q]-P[t]
        def histogram(S):
            ranks=[g(1)]+[g(q)for q in S]+[0]
            return Counter({k:x-y for k,(x,y)in enumerate(zip(ranks,ranks[1:]))})
        def drop(S,q):return tuple(x for x in S if x!=q)
        A1=drop(A,A[0]);cs=histogram(A);ds=histogram(A1)
        p,s=greedy(cs,False),greedy(ds,False)
        Q=len(A);slack=1+Q+2*F(3+Q,4)
        gap=min(mean(histogram(Z))-mean(histogram(drop(Z,q))) for Z in (A,A1) for q in Z)
        assert gap>slack and q_all(A,A1,t)
        assert min(greedy(histogram(drop(A,q)),False)for q in A[1:])>s
        assert mean(cs)-(1+Q)-F(3+Q,4)>s
        out.writerow([n,b,t,len(A),prod(A),sum((k+1)*v for k,v in cs.items()),p,s,gap,slack])


def q_all(A,A1,t):
    return min(prod(A),prod(A1))>t


if __name__=="__main__":main(sys.argv[1])
