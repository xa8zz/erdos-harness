from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory

from independent_budget import capacity, liftable, partitions


@cache
def offer(xs, cap):
    slack = cap - sum(xs)
    rem = tuple(sorted(x for x in xs if x <= slack))
    r = len(rem)
    if not r:
        return Q(1)
    if r == 1 or sum(rem[:2]) > slack:
        return Q(1, 1 + slack // rem[0])
    return Q(r**r * prod(rem), (slack + sum(rem))**r)


def donors():
    layers = selected = 0
    for m in (18, 25, 31):
        for donor in partitions(m):
            k = Counter(donor)
            bins = defaultdict(list)
            for n in range(1, len(k) + 1):
                for es in combinations(k, n):
                    q = offer(es, m)
                    assert q <= Q(1, capacity(es, m))
                    bins[sum(es)].append((es, q*prod(k[a] for a in es)))
            for rows in bins.values():
                layers += 1
                if sum(v for _,v in rows) <= 1:
                    continue
                for n in range(1,len(rows)+1):
                    for sub in combinations(rows,n):
                        if sum(v for _,v in sub)>1:
                            selected += 1
                            assert not liftable([set(es) for es,_ in sub])
    return layers,selected


def probes():
    rng = Random(220708)
    data, values = [], []
    for _ in range(280):
        xs = [rng.randrange(1, 65) for j in range(rng.randrange(3, 10))]
        cap = sum(xs) + rng.randrange(17)
        h = rng.randrange(1,len(xs))
        known = [rng.randrange(2) for x in xs]
        survival = Q(1)
        for r in range(1,len(xs)+1):
            for js in combinations(range(len(xs)),r):
                if all(j in js for j in range(h)):
                    continue
                es=tuple(xs[j] for j in js)
                g=offer(es,cap) if all(known[j] for j in js) else Q(r**r*prod(es),cap**r) if r<=3 else 0
                survival /= 1+g
        values.append(survival)
        data.append([cap,len(xs),h,*(q for i,x in enumerate(xs) for q in (x,int(i<h),known[i]))])
    with TemporaryDirectory() as td:
        exe=Path(td)/"transfer"
        run(["g++","-std=c++20","-O3",str(Path(__file__).with_name("locked_transfer.cpp")),"-o",exe],check=True)
        out=run([exe,"--pair-locked-smooth","--probe"],input="\n".join(" ".join(map(str,p)) for p in data),
                text=True,capture_output=True,check=True)
    native=list(map(int,out.stdout.split()))
    assert len(native)==len(values) and all(Q(v,10**12)>=p for v,p in zip(native,values))
    return len(values)


def quotient_witness():
    es=[{49,51},{40,9,51},{49,40,11}]
    assert liftable(es)
    assert all(sum(e)==100 for e in es)
    assert all(sum(sorted(e)[:2])<=60 for e in es[1:])
    assert offer(tuple(es[0]),160)==Q(1,2)
    s=sum(offer(tuple(e),160) for e in es)
    assert s < 1
    return s


if __name__=="__main__":
    print("two distinct replacement fibers, exact load:",quotient_witness())
    print("finite donor layers / nonliftable overweight subfamilies:",donors())
    print("native directed products:",probes())
