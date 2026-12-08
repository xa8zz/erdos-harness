"""Independent ordinary integer knapsack DP for the compressed counterexample."""
from fractions import Fraction as F
from math import comb, log, factorial
from pairs import capacity, interval, balanced


def dp(weights,C):
    states=[1]*(C+1)
    for v in weights:
        states=[max((q*states[b-q*v] for q in range(1,b//v+1)),default=0) for b in range(C+1)]
    return states[C]


def main():
    for r,l,w,a,B in [(48,12,2,1,2**36),(46,12,5,3,38654705664),(46,13,17,12,97844723712),
                       (200,7,20,1,1999240167424)]:
        C=r*(w+2*a)
        ws=(w+a,)*(r-l)+(a,)*l
        assert dp(ws,C)==capacity(r,l,w,a)[0]==B
        assert comb(r,l)>B
        print("independent DP",r,l,w,a,"C",C,"b",B,"load",F(comb(r,l),B),flush=True)
    # Cross-audit open interval constraints against direct exact clipping
    # at all cell interiors and all cost-breakpoint boundaries on small cases.
    tests=0
    for r in range(2,13):
        for l in range(1,r):
            M=comb(r,l)
            for d in range(1,8):
                for n in range(1,22):
                    x=F(n,d)
                    B=capacity(r,l,n,d)[0]
                    for U in (B-1,B,B+1,M-1):
                        if U<1:continue
                        a=interval(r,l,U)
                        inside=a is not None and a[0]<x<a[1]
                        assert inside==(B<=U),(r,l,n,d,B,U,a)
                        tests+=1
    print("independent exact ratio-membership checks",tests)
    for l in (6,7,10,20,40):
        r=max(10000,5*l*l)
        w=max(1,round(log(2)*r/l))
        b,_,_=capacity(r,l,w)
        limit=F(l**l,2**l*factorial(l));actual=F(comb(r,l),b)
        print("asymptotic diagnostic",l,r,"integer load",float(actual),"limit",float(limit))


if __name__=="__main__":main()
