"""Directed upper transfer for globally simultaneous prime/pair/triple offers."""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from target_renewal import ceil_fraction, ceil_power

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"a2-upper"))
from buchstab_certificate import euler_box, interval, omega_cells, prime_moment


Q=10**13


def h4():
    a=[F(1,2),F(1,4),F(1,8),F(1,8)]
    return prod(1/(1+k**k*prod(s)) for k in [1,2,3] for s in combinations(a,k))


def verify(c,m,b,mesh,cap_mesh=0):
    v,w=interval(c,mesh,9,omega_cells(mesh,9),euler_box())
    assert w < -1
    comp=w/(1+w)-prime_moment(c)[0]
    e=1-c
    ts=[ceil_power(F(j,m),e.numerator,e.denominator,Q) for j in range(m//2+1)]
    masses=[ceil_fraction(Q*(v-u+F(1,Q))/e) for u,v in zip(ts,ts[1:])]
    data=f"{m} {b} {ceil_fraction(Q*comp)} {ceil_fraction(Q*h4())} {cap_mesh}\n"+" ".join(map(str,masses))
    if cap_mesh:
        from coupon_certificate import Box
        from pair_coupon_certificate import lower_cap_table
        cdf=lower_cap_table(c,cap_mesh,Box(v/(1+v),w/(1+w)),Box(*prime_moment(c)))
        pt=[0]+[(Q/ceil_power(F(i,m),c.numerator,c.denominator,Q)).__floor__() for i in range(1,m+1)]
        data+="\n"+" ".join(map(str,cdf))+"\n"+" ".join(map(str,pt))
    with TemporaryDirectory() as td:
        exe=Path(td)/"triples"
        run(["c++","-std=c++20","-O3",str(HERE/"global_triples.cpp"),"-o",str(exe)],check=True)
        ret=run([str(exe)],input=data,text=True,capture_output=True,check=True)
    lines=ret.stdout.splitlines()
    B=[list(map(int,x.split())) for x in lines[1:]]
    f=[Q]*(b+1)
    for _ in range(30):
        g=[sum(x*y for x,y in zip(row,f)) for row in B]
        f=[max(1,x*Q//max(g)) for x in g]
    bound=max(F(sum(x*y for x,y in zip(row,f)),Q*z) for row,z in zip(B,f))
    print("c",c,"mesh",m,"child bins",b,"M-I upper",float(comp),"rank>=4 price",float(h4()))
    extra,save=map(int,lines[0].split())
    print("rank-3 positive correction",extra/Q,"rank>=4 credit",save/Q,
          "composite row",B[0][0]/Q,B[0][1]/Q,B[0][-1]/Q)
    print("positive integer vector",f)
    print("certified max Kf/f <=",bound,"=",float(bound),"contraction",bound<2)
    return bound


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("c",type=F,nargs="?",default=F(7,12))
    p.add_argument("--grid",type=int,default=480);p.add_argument("--bins",type=int,default=20)
    p.add_argument("--moment-grid",type=int,default=50000)
    p.add_argument("--cap-grid",type=int,default=0)
    p.add_argument("--require",action="store_true")
    opts=p.parse_args()
    bound=verify(opts.c,opts.grid,opts.bins,opts.moment_grid,opts.cap_grid)
    if opts.require:
        assert bound < 2
