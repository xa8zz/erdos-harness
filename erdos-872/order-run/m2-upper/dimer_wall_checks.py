import argparse
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory

from dimer_clone_wall import Q, tail_coefficients
from target_renewal import ceil_fraction


@cache
def clone(x, cap):
    if not x:
        return 1
    a, *other = x
    return max((j * clone(tuple(other), cap - j * a)
                for j in range(1, 1 + (cap - sum(other)) // a)), default=0)


def path(cap, rng):
    blocks = []
    while cap >= 3:
        dimers = [(a, b) for a in range((cap + 3)//4, cap//2+1)
                  for b in range((cap - a)//2 + 1, min(a, cap-a-1) + 1)]
        if dimers and rng.random() < .6:
            head = rng.choice(dimers)
        else:
            head = (rng.randrange(cap//2+1, cap),)
        blocks.append(head)
        cap -= sum(head)
    return blocks


def real_value(cap, roots):
    a = sum(roots, ())
    h = len(roots[0])
    return prod(F(b, 1+b)
                for r in range(1, len(a)+1)
                for j in combinations(range(len(a)), r)
                if not all(i in j for i in range(h))
                for b in [clone(tuple(a[i] for i in j), cap)])


def calc(exe):
    rng = Random(610252)
    tests, actuals = [], []
    for n in (39, 64, 81, 128, 243, 380):
        for _ in range(70):
            roots = path(n, rng)
            if len(roots)<2:
                continue
            head, kid = roots[:2]
            R = n-sum(head)
            u = F(R, n)
            v = F(R-sum(kid), R)
            a, b = (list(map(lambda x: F(x,n),head)) if len(head)==2 else [F(0)]*2)
            ka = F(kid[0],R) if len(kid)==2 else F(0)
            tests.append([ceil_fraction(Q*u),ceil_fraction(Q*a),ceil_fraction(Q*b),
                          (Q*v).__floor__(),ceil_fraction(Q*v),(Q*ka).__floor__(),
                          ceil_fraction(Q*ka),int(len(kid)==2)])
            actuals.append(real_value(n,roots))
    inp="\n".join(" ".join(map(str,x)) for x in [tail_coefficients(),*tests])
    out=run([exe,"--probe"],input=inp,text=True,capture_output=True,check=True)
    lows=[F(int(x),Q) for x in out.stdout.split()]
    assert len(lows)==len(actuals) and all(0 <= l <= a for l,a in zip(lows,actuals))
    print("directed full exterior factor versus exhaustive actual clone product:",len(lows),"paths")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--exe")
    args=p.parse_args()
    with TemporaryDirectory() as td:
        exe=args.exe or str(Path(td)/"check")
        if not args.exe:
            run(["g++", "-O3", "-std=c++20", str(Path(__file__).with_name("dimer_clone_wall.cpp")),
                 "-o", exe],check=True)
        calc(exe)
