from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory

from independent_budget import capacity,liftable,partitions


@cache
def full(es,R,shift):
    s=R-sum(es);xs=sorted(a for a in es if a<=s)
    budget=s+sum(xs);r=len(xs)
    if not r:return F(1)
    if r==1 or xs[0]+xs[1]>s:return F(1,1+s//xs[0])
    if r==2:return F(1,capacity(tuple(xs),budget))
    h=xs[-1]
    if shift and 3*h>budget:
        return F(r**r*2**(r-1)*prod(xs[:-1]),3**r*(budget-h)**(r-1))
    return F(r**r*prod(xs),budget**r)


def donors():
    n=hi=0
    for R in (22,28,32):
        for Y in partitions(R):
            k=Counter(Y);rows=defaultdict(list)
            for r in range(1,len(k)+1):
                for e in combinations(k,r):
                    w=full(e,R,True)
                    assert w<=F(1,capacity(e,R))
                    hi+=w>full(e,R,False)
                    rows[sum(e)].append((e,w*prod(k[a] for a in e)))
            for rs in rows.values():
                n+=1
                if sum(v for _,v in rs)<=1:continue
                for j in range(1,len(rs)+1):
                    for ss in combinations(rs,j):
                        if sum(v for _,v in ss)>1:assert not liftable([set(e) for e,_ in ss])
    return n,hi


def native(exe,shift):
    rng=Random(794113);rows=[];truth=[]
    for _ in range(520):
        a=[rng.randrange(1,150) for _ in range(rng.randrange(1,4))]
        h=rng.randrange(1,240);R=h+sum(a)+rng.randrange(1,350)
        rows.append([R,h,h,len(a),len(a),*(z for x in a for z in (x,1,x)),*a])
        v=F(1)
        for k in range(len(a)+1):
            for e in combinations(a,k):v/=1+full((h,*e),R,shift)
        truth.append(v)
    ret=run([exe,"--low-degree","7","--integer-pairs",*(["--shift-heavy"] if shift else []),"--low-probe"],
            input="\n".join(" ".join(map(str,r)) for r in rows),capture_output=True,text=True,check=True)
    vs=list(map(int,ret.stdout.split()))
    assert len(vs)==len(rows) and all(F(v,10**12)>=w for v,w in zip(vs,truth))
    return len(vs)


if __name__=="__main__":
    print("all-pair/shifted donor layers, improved high incidences:",donors())
    with TemporaryDirectory() as td:
        exe=Path(td)/"probe"
        run(["g++","-std=c++20","-O3",Path(__file__).with_name("locked_transfer.cpp"),"-o",exe],check=True)
        print("rational low binary checks:",native(exe,False)+native(exe,True))
