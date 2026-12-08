from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random

from dimer_wall_checks import clone, path


def factors(atoms, cap):
    return {ids: F(b, 1+b)
            for k in range(1, len(atoms)+1)
            for ids in combinations(range(len(atoms)),k)
            for b in [clone(tuple(atoms[j] for j in ids), cap)]}


if __name__=="__main__":
    rng=Random(707413)
    cuts=axes=0
    for n in (65, 100, 192, 243, 320):
        for _ in range(40):
            roots=path(n,rng)
            if len(roots)<2:
                continue
            xs=sum(roots,())
            allf=factors(xs,n)
            for j in range(1,len(roots)):
                out=sum(roots[:j],())
                inside=sum(roots[j:],())
                size=len(out)
                mixed=prod(v for ids,v in allf.items() if max(ids)>=size and
                           any(i not in ids for i in range(size)))
                assert prod(allf.values()) == mixed*prod(factors(out,n).values())*prod(factors(inside,n-sum(out)).values())
                cuts+=1
            for ids in allf:
                if len(ids)<=3 or all(i in ids for i in range(len(roots[0]))):
                    continue
                small=tuple(xs[i] for i in ids[-3:])
                b=clone(small, n-sum(xs[i] for i in ids[:-3]))
                assert F(1,b) <= 12**3*prod(F(v,n) for v in small)
                axes+=1
    print("exact prime/dimer cut identities:",cuts,"three-axis remote price bounds:",axes)
