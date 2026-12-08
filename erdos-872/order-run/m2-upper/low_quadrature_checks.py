from fractions import Fraction as Q
from itertools import combinations
from math import prod
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory

from quotient_checks import offer


def low_probes(exe,K):
    rng=Random(48130)
    cases,expected=[],[]
    for k in range(440):
        n=rng.randrange(2,9)
        lo=[rng.randrange(0,2000) for _ in range(n)]
        hi=[x+rng.randrange(0,30) for x in lo]
        known=set(rng.sample(range(n),rng.randrange(0,min(n,3)+1)))
        px=[rng.randrange(1,1600) for _ in range(rng.randrange(1,9))]
        h=rng.choice([-1,rng.randrange(5,3800)])
        hh=0 if h<0 else h+rng.randrange(0,35)
        cap=hh+max(sum(hi),sum(px))+rng.randrange(1,3000)
        s=([h] if h>=0 else [])
        hs=([hh] if h>=0 else [])
        def sm(v):
            return Q(len(v)**len(v)*prod(v),cap**len(v)) if 0<len(v)<=K else Q(0)
        dv=pv=Q(1);ds=ps=Q(0)
        for r in range(n+1):
            for js in combinations(range(n),r):
                kx=s+[lo[i] for i in js]
                if not kx or min(kx)<=0:continue
                if set(js)<=known:
                    g=offer(tuple(kx),cap)
                    dv/=1+g
                    pv*=min(Q(1),(1+sm(hs+[hi[i] for i in js]))/(1+g))
                elif len(kx)>3:ds+=sm(kx)
                else:dv/=1+sm(kx)
        for r in range(K+1-len(s)):
            for xs in combinations(px,r):
                x=s+list(xs)
                if len(x)>3:ps+=sm(x)
                else:pv/=1+sm(x)
        dv/=1+ds;pv/=1+ps
        expected.append(min(dv,pv))
        cases.append([cap,h,hh,n,len(px),*(v for j,x in enumerate(lo)
                     for v in (x,int(j in known),hi[j])),*px])
    out=run([exe,"--low-degree",str(K),"--low-probe"],input="\n".join(" ".join(map(str,c)) for c in cases),
            capture_output=True,text=True,check=True)
    results=list(map(int,out.stdout.split()))
    assert len(results)==len(expected)
    assert all(x>=p*10**12 for x,p in zip(results,expected))
    assert max(Q(x,10**12)-p for x,p in zip(results,expected))<Q(1,10**9)
    return len(results)


def width(m,a,v):
    return max(0,min(12*(a+1),6*m,12*m-4*v)-max(12*a,6*m-v))


def tiles():
    cnt=0
    for m in (36,72,144):
        for a in range(1,m//2):
            for j in range(2*m):
                l,h=width(m,a,j),width(m,a,j+1)
                if l or h:
                    assert 0<=min(l,h)<=max(l,h)<=12
                    for q in (Q(1,5),Q(1,2),Q(4,5)):
                        assert width(m,a,j+q)==(1-q)*l+q*h
                    u0,u1=Q(j,6),Q(j+1,6)
                    i=j//6;bb=m-i-a-2
                    upper=(a+1)*bb
                    lower=a*(m-i-a) if 2*a>=m-i else Q((m-i)**2,4)
                    for u in (u0,u1):
                        al=max(Q(a),(m-u)/2);ah=min(Q(a+1),Q(m,2),m-2*u)
                        if al>ah:continue
                        for x in (al,(al+ah)/2,ah):
                            assert 0<upper<=x*(m-u-x)<=lower
                    cnt+=1
    return cnt


if __name__=="__main__":
    with TemporaryDirectory() as td:
        exe=str(Path(td)/"low")
        run(["g++","-O3","-std=c++20",str(Path(__file__).with_name("locked_transfer.cpp")),"-o",exe],check=True)
        print("rational low-root factors vs directed native:",sum(low_probes(exe,K) for K in (3,5,7)))
    print("exact clipped polygon tiles / density enclosures:",tiles())
