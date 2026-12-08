from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from math import prod


def allocations(xs,n,prefix=()):
    if not xs:
        yield prefix
    else:
        for k in range(1,1+(n-sum(xs[1:]))//xs[0]):
            yield from allocations(xs[1:],n-k*xs[0],(*prefix,k))


def check():
    cases=0
    for n in (11,17,23,29):
        for k in range(1,5):
            for xs in combinations_with_replacement(range(1,8),k):
                if sum(xs)>n:continue
                opt=[];top=0
                for v in allocations(xs,n):
                    score=prod(v)
                    if score>top:top=score;opt=[]
                    if score==top:opt.append(v)
                for low in range(1,k+1):
                    h,u=sum(xs[low:]),sum(xs[:low])
                    for v in opt:
                        for z in range(low):
                            assert 2*k*(v[z]+1)*xs[z]>=n-h-2*u
                            cases+=1
    for n in range(1,10):
        xs=[F(1,2**i) for i in range(1,n+1)]
        for r in (1,3,17,242):
            a=sum((r+k)*min(s) for k in range(1,n+1) for s in combinations(xs,k))
            b=sum(x*(r*2**j+F((j+2)*2**j,2)) for j,x in enumerate(xs))
            assert a==b<=(r+1)*sum(x*3**j for j,x in enumerate(xs))
    print(cases,"maximizer/tiny-axis exchange tests; 36 exact angular subset identities")


if __name__=="__main__":check()
