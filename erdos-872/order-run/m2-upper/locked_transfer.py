import argparse
from fractions import Fraction as F
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from global_triples import HERE, ceil_fraction, ceil_power, euler_box, h4, interval, omega_cells, prime_moment
from coupon_certificate import Box
from pair_coupon_certificate import fixed, Q as CQ, up


Q=10**12


def cap_enclosure(c,n,moment,prime):
    pow2=[(0,0)]+[fixed(Box(F(j,n)).power(-c)) for j in range(1,n+1)]
    lo,hi=[0]*(n+1),[0]*(n+1)
    lo[n//2],hi[n//2]=fixed(moment-prime)
    for j in range(n//2,n-1):
        lo[j+1]=lo[j]+pow2[n-j][0]//(j+1)
        hi[j+1]=hi[j]+up(pow2[n-j-1][1],j)
    lo[n],hi[n]=fixed(moment)
    for j in range(n//2-1,0,-1):
        x=n*j//(n-j)
        y=up(n*(j+1),n-j-1)
        if x<=j:
            hi[:j+1]=[hi[j+1]]*(j+1)
            break
        lo[j]=max(0,lo[j+1]-up(hi[y]*pow2[n-j-1][1],j*CQ))
        hi[j]=hi[j+1]-lo[x]*pow2[n-j][0]//((j+1)*CQ)
        assert 0<=lo[j]<=hi[j]
    lo[0]=hi[0]=0
    return lo,hi


def verify(c,m,b,t,mesh,cm,exe,memory=0,hg=0,db=0,fg=0,pair_locked_smooth=False):
    assert m%(2*b)==0 and m%(2*t)==0 and cm%(2*t)==0
    assert not memory or b%memory==0
    assert not hg or (m%hg==0 and hg%(2*t)==0)
    assert not db or m%(3*db)==0
    assert not fg or (hg and hg%fg==0 and fg%(2*t)==0)
    v,w=interval(c,mesh,9,omega_cells(mesh,9),euler_box())
    assert w < -1
    lc,hc=cap_enclosure(c,cm,Box(v/(1+v),w/(1+w)),Box(*prime_moment(c)))
    cms=[up((hc[(j+1)*cm//(2*t)]-lc[j*cm//(2*t)])*Q,CQ) for j in range(t)]
    e=1-c
    ts=[ceil_power(F(j,m),e.numerator,e.denominator,Q) for j in range(m//2+1)]
    masses=[ceil_fraction(Q*(v-u+F(1,Q))/e) for u,v in zip(ts,ts[1:])]
    lowmass=[max(0,(Q*(v-u-F(1,Q))/e).__floor__()) for u,v in zip(ts,ts[1:])]
    pt=[0]+[(Q/ceil_power(F(j,m),c.numerator,c.denominator,Q)).__floor__() for j in range(1,m+1)]
    data=[m,b,t,cm,ceil_fraction(Q*h4()),memory,hg,db,fg,*cms,*masses,*lowmass,*(x*Q//CQ for x in lc),*pt]
    out=run([exe,*(["--pair-locked-smooth"] if pair_locked_smooth else [])],
            input=" ".join(map(str,data)),text=True,capture_output=True,check=True)
    M=[list(map(int,row.split())) for row in out.stdout.splitlines()]
    f=[Q]*len(M)
    for _ in range(28):
        y=[sum(a*z for a,z in zip(row,f)) for row in M]
        f=[max(1,x*Q//max(y)) for x in y]
    bound=max(F(sum(a*z for a,z in zip(row,f)),Q*y) for row,y in zip(M,f))
    print("sum of upper composite-bin masses:",sum(cms)/Q)
    print(out.stderr.strip())
    print("locked known-factor upper:",bound,f"= {float(bound):.10f}",bound<2)
    return bound


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("c",type=F,nargs="?",default=F(".595"))
    ap.add_argument("--grid",type=int,default=640)
    ap.add_argument("--bins",type=int,default=20)
    ap.add_argument("--types",type=int,default=4)
    ap.add_argument("--moment-grid",type=int,default=50000)
    ap.add_argument("--cap-grid",type=int,default=8000)
    ap.add_argument("--memory",type=int,default=0)
    ap.add_argument("--third",type=int,default=0)
    ap.add_argument("--dimer-bins",type=int,default=0)
    ap.add_argument("--fourth",type=int,default=0)
    ap.add_argument("--pair-locked-smooth",action="store_true")
    ap.add_argument("--exe")
    ap.add_argument("--require",action="store_true")
    a=ap.parse_args()
    with TemporaryDirectory() as td:
        exe=a.exe or str(Path(td)/"locked")
        if not a.exe:run(["g++","-O3","-std=c++20",str(HERE/"locked_transfer.cpp"),"-o",exe],check=True)
        res=verify(a.c,a.grid,a.bins,a.types,a.moment_grid,a.cap_grid,exe,a.memory,a.third,a.dimer_bins,a.fourth,a.pair_locked_smooth)
    if a.require:assert res<2
