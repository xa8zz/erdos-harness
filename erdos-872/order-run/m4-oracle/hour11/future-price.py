from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
from random import Random
from subprocess import check_call, check_output
from sys import argv
from tempfile import TemporaryDirectory


Q, S = 10**9, 10**12

probe = """
#include <iostream>
#include <vector>
#include "upper_pack.hpp"
#include "relative_pack.hpp"
int main(){
    int n;std::cin>>n;
    for(int k=0;k<n;k++){
        H h,y,ax;Relative r;Relative::List l;
        std::cin>>h.r>>y.r>>y.u;
        ax.r=y.r;
        for(int j=0;j<h.r;j++)std::cin>>h.a[j]>>r.lo[j]>>r.hi[j];
        for(int j=0;j<y.r;j++)std::cin>>y.a[j]>>ax.a[j]>>ax.b[j];
        r.walk(h,l,0,0,1,Q);
        std::cout<<r.price(y,h.r,l,ax)<<"\\n";
    }
}"""


def cap(xs):
    den = lcm(*(v.denominator for v in xs))
    X = sorted((int(v*den) for v in xs),reverse=True)
    remainders = [sum(X[j+1:]) for j in range(len(X))]
    def rec(i, rem):
        m = (rem-remainders[i])//X[i]
        assert m >= 1
        if i == len(X)-1:
            return m
        return max(k*rec(i+1,rem-k*X[i]) for k in range(1,m+1))
    return rec(0,den)


def subsets(xs):
    for k in range(len(xs)+1):
        yield from combinations(xs,k)


def lower(x):
    return (x*Q).__floor__()


def upper(x):
    return (x*Q).__ceil__()


def test(src):
    rng = Random(872601)
    jobs, expected = [], []
    masks = 0
    for ex in range(60):
        rank = 3 + ex%2
        t = [F(rng.randint(8,14),8)]
        if t[0] == 1:
            t[0] += F(1,8)
        for _ in range(rank-1):
            t.insert(0,2+F(rng.randint(0,7),8)*(t[0]-1))
        old, unit, rel = [], F(1), []
        for a in t:
            s = 1/a
            old.append(unit*s)
            rel.append(s)
            unit *= 1-s
        m = ex%3
        yrel = [F(rng.randint(5,10),16),F(rng.randint(8,13),16)][:min(m+1,2)]
        y, room = [], F(1)
        for yy in yrel:
            y.append(room*yy)
            room *= 1-yy
        zs = (room*F(1,3),room*F(2,3))
        delta = F(1+(ex%8),10**5)
        row = [rank,len(y),lower(max(0,room-2*delta))]
        for a, ss in zip(old,rel):
            row.extend((lower(a-delta),lower(ss-delta),upper(ss+delta)))
        for a, ss in zip(y,yrel):
            row.extend((lower(a-2*delta),lower(ss-delta),upper(ss+delta)))
        jobs.append(row)
        ans = F(1)
        for a in subsets(tuple(old)):
            if len(a) == rank:
                continue
            for b in subsets(tuple(unit*z for z in y)):
                known = a+b
                for x in ([known] if known else []) + [known+(unit*z,) for z in zs]:
                    cc = cap(x)
                    ans *= F(cc,cc+1)
                    masks += 1
        expected.append(ans)
    with TemporaryDirectory() as d:
        cpp, exe = Path(d)/"probe.cpp", str(Path(d)/"probe")
        cpp.write_text(probe)
        check_call(["g++","-std=c++20","-O2",f"-I{src}",str(cpp),"-o",exe])
        text = str(len(jobs))+"\n"+"\n".join(" ".join(map(str,row)) for row in jobs)
        got = list(map(int,check_output([exe],input=text,text=True).split()))
    assert len(got)==len(expected) and all(F(g,S)>=y for g,y in zip(got,expected))
    print("actual relative future bank vs exact charged-mask product:",len(jobs),
          "enclosed roots, exact mask packings",masks)


if __name__ == "__main__":
    test(Path(argv[1]).resolve())
