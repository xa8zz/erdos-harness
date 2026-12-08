"""Independent finite check of the arithmetic structure of the burn-squared start."""

import math


def canonical(x):
    exponents=[]
    for p in range(2,x+1):
        if any(p%j==0 for j in range(2,math.isqrt(p)+1)):continue
        e=0
        while x%p==0:e+=1;x//=p
        exponents.append(e)
        if x==1:break
    return all(a>=b for a,b in zip(exponents,exponents[1:]))


def check(stop=500):
    for n in range(2,stop+1):
        ds={x:[d for d in range(2,x+1) if x%d==0] for x in range(n//2+1,n+1)}
        sq={x:sum((n//d-1)**2 for d in v) for x,v in ds.items()}
        for x,d in ds.items():
            diff=sum(1/a**2 for a in d)-sq[x]/n**2
            assert -1e-14<=diff<=4*(1+math.log(n))/n
        best=max(sq.values())
        assert any(v==best and canonical(x) for x,v in sq.items())
    print(f"score sandwich and existence of a gapless decreasing-exponent maximizer: n=2..{stop}")


if __name__=="__main__":
    check()
