from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations,product


def check():
    sizes=(2,3,2,2,2,2,3,2,2);family=list(product(*(range(n) for n in sizes)))
    signatures=list(permutations(range(3)))
    cases=0
    for axis in range(9):
        sig=next(s for s in signatures if 3*(axis//3)+s[axis//3]==axis)
        ix=tuple(3*i+s for i,s in enumerate(sig))
        for seed in range(19):
            cover=defaultdict(list);actual=0
            for h in range(3):
                for d in family:
                    fail=(d[3*(axis//3)]==d[3*(axis//3)+1]) and (sum((j+seed+1)*v for j,v in enumerate(d))+3*h)%(seed+3)<2
                    cover[(h,*(d[j] for j in ix))].append(int(fail));actual+=int(fail)
            prob=F(actual,3*len(family));M=len(cover)
            prices={e:F((e[0]+sum(e[1:]))%5+3,3) for e in cover}
            L={e:F(sum(f),len(f)) for e,f in cover.items()}
            assert sum(L.values())/M==prob
            assert prob<=sum(prices[e]*L[e] for e in L)/M<=max(prices.values())*prob
            worst=max(range(3),key=lambda h:sum(v for e,v in L.items() if e[0]==h))
            assert sum(prices[e]*L[e] for e in L if e[0]==worst)/M<=max(prices.values())*prob
            cases+=1
    for m in range(2,45):
        p={v:F(sum(v==w for w in range(m)),m) for v in range(m)}
        assert sum(p.values())/m==F(1,m) and sum(z>0 for z in p.values())==m
    print(cases,"incompatible-option normalized lifts;",43,"diagonal projection obstructions")


if __name__=="__main__":check()
