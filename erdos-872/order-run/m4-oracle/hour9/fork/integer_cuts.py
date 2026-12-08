from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from random import Random


@cache
def cap(xs,left):
    if not xs:
        return 1
    x,*tail=xs
    return max((k*cap(tuple(tail),left-k*x) for k in range(1,1+(left-sum(tail))//x)),
               default=0)


@cache
def slack(xs,left):
    if not xs:
        return left
    x,*tail=xs
    return max((k*slack(tuple(tail),left-k*x) for k in range(1,1+(left-sum(tail))//x)),
               default=0)


def subsets(xs):
    return (tuple(xs[i] for i in v) for n in range(len(xs)+1) for v in combinations(range(len(xs)),n))


def asset(P,C):
    R=C-sum(P)
    return sum((F(R,slack(S,C)) for S in subsets(P) if len(S)<len(P)),F())


def main():
    rng=Random(90472)
    resets=mixed=forced=0
    for _ in range(800):
        C=rng.randrange(85,181)
        D=C
        P=[]
        for _ in range(rng.randrange(1,4)):
            if D<15:
                break
            h=rng.randrange(D//2+1,3*D//4+1)
            P.append(h)
            D-=h
        assert D>0 and all(h>D for h in P)
        p=rng.randrange(D//2+1,D)
        R=D-p
        P=tuple(P)
        assert asset(P+(p,),C)<=F(R,D)*(1+3*asset(P,C))
        resets+=1
        for S in subsets(P):
            if len(S)<len(P):
                assert 2*slack(S+(p,),C)>=slack(S,C)
        for T in subsets((p,)):
            assert cap(P+T,C)==cap(T,D)
            forced+=1
        # Any old proper subset; current and arbitrarily split finite tail
        # in integral units. The tested inequality is rational, not a log.
        if D<24:
            continue
        H=(D//3,D//4)
        ys=(1,D//24)
        if sum(ys)*6>D:
            continue
        for S,U,T in product(tuple(subsets(P)),tuple(subsets(H)),tuple(subsets(ys))):
            if len(S)==len(P) or not (U or T):
                continue
            lb=F(slack(S,C),16*D)
            for y in T:
                lb*=F(D,4*len(T)*y)
            assert cap(S+U+T,C)>=lb
            mixed+=1
    print("reset inequalities",resets,"proper-mixed explicit capacities",mixed,"full-prefix identities",forced)


if __name__=="__main__":
    main()
