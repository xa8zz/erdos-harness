from itertools import combinations
from math import ceil,isqrt,log,prod


def check(n,b,a):
    sp=list(range(n+1))
    for p in range(2,isqrt(n)+1):
        if sp[p]==p:
            for x in range(p*p,n+1,p):
                if sp[x]==x:sp[x]=p
    rough=[1]*(n+1);sf=bytearray([1])*(n+1)
    for x in range(2,n+1):
        p=sp[x];q=x//p
        if not sf[q] or q%p==0:sf[x]=0
        rough[x]=rough[q]*(p if p>b else 1)
    M=int(n/log(n)**a);D={x for x in range(2,n+1) if sf[x] and rough[x]<=M}
    shell={x for x in D if x*2>n};scope=[p for p in range(b//2+1,b+1)if sp[p]==p]
    r=ceil(a*log(log(n))/log(b/2));seen=set();zs=0
    for t in combinations(scope,r):
        z=prod(t);assert z>=log(n)**a;zs+=1
        for y in range(n//(2*z)+1,n//z+1):
            if not sf[y]or rough[y]!=y:continue
            assert z*y in shell and z*y not in seen
            seen.add(z*y)
    for x in D:
        q=x
        while q>1:
            p=sp[q];q//=p
            assert x//p==1 or x//p in D
    return n,b,a,M,len(D),len(shell),len(seen),zs


if __name__=="__main__":
    for n,b,a in ((10000,11,1),(100000,19,1),(500000,29,1.2),(1000000,47,2)):
        print(*check(n,b,a))
