from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import log,prod


def ledger(values,budget,C):
    d=len(values);K=C*d
    @cache
    def opt(J,room,seats):
        if not J:return 1
        i,*tail=J;tail=tuple(tail);ci=values[i]
        upper=min((room-sum(values[j]for j in tail))//ci,seats-len(tail))
        if not tail:return max(upper,0)
        return max(k*opt(tail,room-k*ci,seats-k)for k in range(1,upper+1))
    z=F(1);active=truth=checked=0
    for r in range(1,d+1):
        for J in combinations(range(d),r):
            c=[values[i]for i in J]
            full=opt(J,budget-1,(budget-1)//min(c));cap=opt(J,budget-1,K)
            lower=prod(1+min(budget//(3*r*v),(C-1)*d//r)for v in c)
            assert 1<=lower<=cap<=full
            if cap<full:
                assert min(c)*C*d<r*budget
                active+=1
            z*=F((cap+1)*full,cap*(full+1));checked+=1
    return log(z.numerator)-log(z.denominator),active,checked


if __name__=="__main__":
    total=0
    for d in range(3,8):
        budget=1<<(d+1)
        for shift in range(3):
            weights=[max(1,(1<<(d-j-1))//(1<<shift))for j in range(d)]
            assert sum(weights)*2<=budget
            for C in (2,4,8,16):
                delta,count,checks=ledger(weights,budget,C);total+=checks
                print(d,shift,C,round(delta,8),count)
    print("independent small knapsack capacities and constructive lower comparisons",total)
