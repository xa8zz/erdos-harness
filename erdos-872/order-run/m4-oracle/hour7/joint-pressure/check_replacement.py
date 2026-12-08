from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod


def masks(xs):
    return [u for k in range(len(xs)+1) for u in combinations(xs,k)]


@cache
def cap(xs, available):
    if len(xs)==1:
        return available//xs[0]
    a=xs[0]
    return max(n*cap(xs[1:],available-n*a)
               for n in range(1,1+(available-sum(xs[1:]))//a))


@cache
def cost(xs):
    if not xs:
        return F(1)
    b=cap(tuple(sorted(xs,reverse=True)),F(1))
    return 1+F(1,b)


checked=empty_tail=full_prefix=0
priors=[(),((F(3,5),),),((F(49,100),F(7,20)),),
        ((F(3,5),),(F(9,20),F(2,5)))]
current=[(F(3,4),),(F(9,20),F(2,5)),(F(19,50),F(8,25),F(7,25))]
for roots in priors:
    R=F(1);prefix=()
    for head in roots:
        prefix+=tuple(R*x for x in head)
        R*=1-sum(head)
    for head in current:
        u=1-sum(head)
        old=tuple(R*x for x in head)
        for k in (1,2,3):
            lam=F(1,4096)
            v=lam*u
            new=(R*(1-v)/k,)*k
            Ck=8*((1<<k)-1)
            for S in masks(prefix):
                for T in ((),(R*u*F(3,5),)):
                    nt=tuple(t*lam for t in T)
                    prev=prod(cost(S+U+T) for U in masks(old))
                    next_=prod(cost(S+U+nt) for U in masks(new))
                    if T:
                        assert next_<=prev
                    else:
                        extra=prod(cost(S+(a,)) for a in old)
                        assert next_<=prev*extra**Ck
                        empty_tail+=1
                    full_prefix+=S==prefix
                    checked+=1
print(checked,"grouped integer energy comparisons;",
      empty_tail,"empty-tail ledgers;",full_prefix,"full older prefixes")
