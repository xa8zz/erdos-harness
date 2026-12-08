from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random


def realcap(x,C):
    caps=[]
    for fixed in range(1<<len(x)):
        if fixed==(1<<len(x))-1:
            caps.append(F(1));continue
        free=[j for j in range(len(x)) if not fixed>>j&1]
        b=F(C-sum(v for j,v in enumerate(x) if fixed>>j&1),len(free))
        if all(b>=x[j] for j in free):
            caps.append(prod(b/x[j] for j in free))
    return max(caps)


def offer(v,C):
    t=sum(v);R=C;rest=[]
    for a in v:
        if a>C-t:R-=a
        else:rest.append(a)
    if not rest:return F(1)
    if len(rest)==1:return F(1,R//rest[0])
    if len(rest)>3:return F(0)
    return 1/realcap(rest,R)


def main():
    rng=Random(87259375)
    bands=locked=multi=monotone=0
    for z in range(1450):
        n=rng.randrange(3,10)
        v=rng.sample(range(1,36),n)
        k=[1 if z%3!=0 else rng.randrange(1,5) for j in range(n)]
        C=sum(c*a for c,a in zip(k,v))+rng.randrange(0,3)
        layers={}
        for size in range(1,n+1):
            for e in combinations(range(n),size):
                xs=[v[j] for j in e]
                t=sum(xs);ls=tuple(j for j in e if v[j]>C-t)
                g=offer(xs,C)
                if not g:continue
                layers.setdefault(t,[]).append((ls,prod(k[j] for j in e)*g))
                if z%17==0 and min(xs)>1:
                    y=[a-F(rng.randrange(4),9) for a in xs]
                    assert offer(y,C)<=g;monotone+=1
        for rows in layers.values():
            assert len({v[0] for v in rows})==1
            assert sum(a for l,a in rows)<=1
            for j in rows[0][0]:assert k[j]==1
            bands+=1;locked+=bool(rows[0][0]);multi+=len(rows)>1
    print(bands,"exact layers;",locked,"nonempty lock sets;",multi,
          "multiple-support layers;",monotone,"rational perturbations")


if __name__=="__main__":main()
