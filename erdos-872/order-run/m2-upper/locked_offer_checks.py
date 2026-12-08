from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from decoder_budget import smooth
from independent_budget import capacity, partitions


def locked(xs, cap):
    slack = cap - sum(xs)
    rem = tuple(x for x in xs if x <= slack)
    budget = cap - sum(x for x in xs if x > slack)
    if not rem:
        return F(1)
    if len(rem) == 1:
        return F(1, budget // rem[0])
    return smooth(rem, budget) if len(rem) <= 3 else F(0)


def budgets():
    checks = 0
    for m in (17, 22, 28, 32):
        for donor in partitions(m):
            counts = Counter(donor)
            expenses = defaultdict(F)
            for k in range(1, len(counts)+1):
                for es in combinations(counts, k):
                    price = locked(es, m)
                    assert price <= F(1, capacity(es, m))
                    expenses[sum(es)] += price * prod(counts[i] for i in es)
            assert max(expenses.values()) <= 1
            checks += 1
    return checks


def discounted(xs, head, cap, actual):
    out = F(1)
    for k in range(1,len(xs)+1 if actual else min(3,len(xs))+1):
        for ids in combinations(range(len(xs)),k):
            if head <= set(ids):
                continue
            parts = tuple(xs[j] for j in ids)
            price = locked(parts,cap) if actual else k**k*prod(parts)/cap**k
            out /= 1+price
    return out


def majorants():
    rng = Random(199605)
    tests=0
    for _ in range(700):
        xs=sorted([F(rng.randrange(1,130)) for _ in range(rng.randrange(4,10))],reverse=True)
        total=sum(xs)
        xs=[x/total for x in xs]
        prefix=F(0)
        for i,x in enumerate(xs):
            prefix+=x
            if x>1-prefix:
                h=i+1
                break
        if h>3 or h==len(xs):
            continue
        head=set(range(h))
        true=discounted(xs,head,F(1),True)
        t=sum(xs[h:])
        lo,hi=F(xs[h]*64//1,64),F(ceilq(xs[h]*64),64)
        a=min(t,hi)
        bound=list(xs[:h])+[a]
        R=t-a
        while R>0:
            v=min(a,R)
            bound.append(v)
            R-=v
        upper=discounted(bound,head,F(1),False)
        for k in range(1,h+2):
            for ids in combinations(range(h+1),k):
                if head <= set(ids):
                    continue
                lows=tuple(xs[j] if j<h else lo for j in ids)
                highs=tuple(xs[j] if j<h else hi for j in ids)
                if not min(lows):
                    continue
                g0=k**k*prod(highs) if k<=3 else F(0)
                upper *= min(F(1),(1+g0)/(1+locked(lows,F(1))))
        assert true<=upper
        tests+=1
    return tests


def ceilq(x):
    return -(-x.numerator//x.denominator)


def native():
    rng=Random(783113)
    probes,values=[],[]
    for _ in range(480):
        xs=sorted((rng.randrange(1,60) for j in range(rng.randrange(3,10))),reverse=True)
        d=sum(xs)+rng.randrange(0,15)
        h=rng.randrange(1,len(xs))
        known=[rng.randrange(2) for x in xs]
        area=F(1)
        for k in range(1,len(xs)+1):
            for js in combinations(range(len(xs)),k):
                if all(j in js for j in range(h)):
                    continue
                es=tuple(xs[j] for j in js)
                g=locked(es,d) if all(known[j] for j in js) else F(k**k*prod(es),d**k) if k<=3 else F(0)
                area/=1+g
        probes.append([d,len(xs),h,*(z for j,x in enumerate(xs) for z in (x,int(j<h),known[j]))])
        values.append(area)
    with TemporaryDirectory() as td:
        exe=str(Path(td)/"lock")
        run(["g++","-O3","-std=c++20",str(Path(__file__).with_name("locked_transfer.cpp")),"-o",exe],check=True)
        out=run([exe,"--probe"],input="\n".join(" ".join(map(str,p)) for p in probes),text=True,
                capture_output=True,check=True)
    vals=list(map(int,out.stdout.split()))
    assert len(vals)==len(values) and all(F(x,10**12)>=v for x,v in zip(vals,values))
    return len(vals)


if __name__=="__main__":
    print("exact mixed-rank locked donor budgets:",budgets(),"actual-profile majorants:",majorants(),
          "directed mixed-known/synthetic C++ products:",native())
