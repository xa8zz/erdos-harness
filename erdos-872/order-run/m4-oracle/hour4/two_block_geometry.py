from fractions import Fraction as F
from itertools import combinations,product
from math import ceil,floor,prod
from random import Random


def clamped_windows():
    tests=0
    for m in range(3,48):
        for D in range(1,9):
            for k in range(2,6):
                w=D+k
                bins=[set(range(i,min(i+w,m)))for i in range(0,m,D)]
                for q in range(m-k):
                    span=list(range(q,q+k+1))
                    for skip in range(k+1):
                        actual=set(span)-{span[skip]}
                        assert any(actual<=b for b in bins);tests+=1
    assert not any({1,3}<={i,i+1,i+2}for i in [0,2,4])
    return tests


def geom():
    gap=F(201,200);th=F(199,1000);g0=F(251,125);gr=F(67,50)
    l=F(163,25100);r=F(767,134000);assert min(l,r)>F(5,1000)
    q=0
    for z in range(200):
        a=F(z,1000)
        for R in [gap*(1+2*a),F(4995,1000)-a]:
            X=1+R+a
            assert R-X/g0-a/2>=l and 1-(1+a)/gr-a/2>=r
            assert F(1667,10000)<1/X and (1+a)/X<F(499,1000)
            assert R/X>F(501,1000) and (R+a)/X<F(83325,100000) and (1+R)/X>F(9,10)
            assert a/(1+a)<F(1661,10000) and 1/(1+a)>F(8339,10000)
            k=floor(X-F(1,100));kp=floor(X-F(5,1000)-F(1,1000000))
            assert kp>=k and kp<=5
            if k>=2:assert 60%(1+kp)==0
            q+=1
    return q


def fixed_swaps():
    rng=Random(4031);tests=0
    p,s,r=[101,103,107],[211,223,227,229,233,239],[431,433,439,443]
    eta=max(F(max(a),min(a))-1 for a in (p,s,r))
    labels=list(product(p,s,r));cs=[11,13,17,19,23,29,31]
    for _ in range(45):
        n=rng.randrange(101*211*431*17,107*239*443*50)
        ws={c:rng.randrange(1,11)for c in cs}
        expanded=sum(v for x in labels for c,v in ws.items() if F(n,2)/(1+eta)**3<prod(x)*c<=n*(1+eta)**3)
        vals={(x,y):max(sum(v for c,v in ws.items() if n<2*pp*x*y*c<=2*n) for pp in p)
              for x,y in product(s,r)}
        for A in combinations(s,4):
            for C in combinations(r,2):
                loc=sum(vals[x,y]for x,y in product(A,C))
                assert loc*len(labels)<=len(A)*len(C)*expanded;tests+=1
    return tests


def ledgers():
    rng=Random(4032);tests=0
    for k in range(2,6):
        for _ in range(256):
            nr=2*rng.randrange(1,6);ns=k+1;W=100
            selected=set(rng.sample(range(ns),k));ghosts={s for s in selected if rng.randrange(5)==0}
            cells={(s,r):[rng.randrange(80),rng.randrange(80),rng.randrange(7)]for s,r in product(range(ns),range(nr))}
            net=[sum(W-cells[s,r][0]-cells[s,r][1]for s in selected-ghosts) for r in range(nr)]
            pos=[max(0,v)for v in net];ordered=sorted(range(nr),key=lambda r:(-pos[r],r))
            chosen=[min(pair,key=lambda x:pos[x])for pair in zip(ordered[::2],ordered[1::2])]
            assert len(chosen)==nr//2
            paid=sum(pos[r]for r in chosen);assert 2*paid>=sum(pos)-max(pos)
            total=sum(max(0,net[r]-sum(cells[s,r][2]for s in selected-ghosts))for r in chosen)
            inherited=sum(v[0]+v[1]for v in cells.values())
            rawgross=len(selected)*nr*W-len(ghosts)*nr*W
            rcap=k*(nr//2)*6
            assert 4*F(total,2)>=rawgross-inherited-max(pos)-2*rcap
            tests+=1
    return tests


if __name__=="__main__":
    print("role and floor endpoint tests",geom())
    print("joint right-truncated pivot subsets",clamped_windows())
    print("adaptive s/r Cartesian triple-exchange inequalities",fixed_swaps())
    print("nonuniform inherited/ghost/sorted-row ledgers",ledgers())
