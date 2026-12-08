import argparse
import gzip
import hashlib
import json
from math import factorial
from fractions import Fraction as F
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from global_triples import HERE, ceil_fraction, ceil_power, euler_box, h4, interval, omega_cells, prime_moment
from coupon_certificate import Box
from pair_coupon_certificate import fixed, Q as CQ, up
from assemble_chart import grid_groups, inflate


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


def extra_pair_variation(h,tilt,integer,shift,K):
    v=min(F(3,2)*h*h,2*h**3/(1-h)) if integer else max(F(),h-F(1,4)) if tilt else F()
    if shift and 3*h>1:
        v+=sum(F(r**r,factorial(r-1))*(F(2,3)**(r-1)/(3*(1-h)**(r-1))-h)*
               (h-F(1,3))**(r-1) for r in range(3,K+1))
    return v


def prime_classes(c,b,split,K,tilt=False,integer=False,shift=False):
    e=1-c
    vals=[ceil_power(F(i,2*b*split),e.numerator,e.denominator,Q) for i in range(b*split+1)]
    mass=[]
    for j in range(b):
        l,h=F(j,2*b),F(j+1,2*b)
        floor=1//h
        der=1+sum(F(k**(k+1),factorial(k))*h**(k-1) for k in range(2,K+1))
        H=(h-l)*der+h*F(floor+1,floor*(floor+2))
        H+=extra_pair_variation(h,tilt,integer,shift,K)
        delta=max(F(),1-H+H**2/2-H**3/6)
        den=vals[(j+1)*split]-vals[j*split]+F(1,Q)
        for u in range(j*split,(j+1)*split):
            num=max(F(),vals[u+1]-vals[u]-F(1,Q))
            mass.append((Q*delta*num*(1-h)/(den*(1-l))).__floor__())
        assert 0<=sum(mass[-split:])<=Q
    return mass


def memory_classes(c,b,mm,split,K,tilt,integer=False,shift=False):
    e=1-c
    vals=[ceil_power(F(i,2*mm*split),e.numerator,e.denominator,Q) for i in range(mm*split+1)]
    slack=lambda h:F((1//h)+1,(1//h)*((1//h)+2)) if h else F()
    single=lambda a:F(1,1//a) if a else F()
    mass=[]
    for j in range(b):
        vl,v=F(j,2*b),F(j+1,2*b)
        for g in range(mm):
            l,h=F(g,2*mm),F(g+1,2*mm)
            der=1+sum(F(k**(k+1),factorial(k))*h**(k-1) for k in range(2,K+1))
            H=(h-l)*der+h*slack(h)
            small=v*(h-l)+v*h*slack(v*h)
            smooth=sum(k**k*v**k*(F(k,factorial(k))*h**(k-1)+
                       ((k-1)*h**(k-2)-k*l**(k-1))/factorial(k-1)) for k in range(2,K+1))
            H+=small+(h-l)*smooth
            H+=extra_pair_variation(v,tilt,integer,shift,K)+extra_pair_variation(h,tilt,integer,shift,K)
            delta=max(1-H+H**2/2-H**3/6,F(1,2**(3*H/2).__ceil__()))
            delta*= (1+single(vl*(1-h)))/(1+single(v*(1-l)))
            den=vals[(g+1)*split]-vals[g*split]+F(1,Q)
            for u in range(g*split,(g+1)*split):
                num=max(F(),vals[u+1]-vals[u]-F(1,Q))
                mass.append((Q*delta*num*(1-h)/(den*(1-l))).__floor__())
            assert 0<=sum(mass[-split:])<=Q
    return mass


def verify(c,m,b,t,mesh,cm,exe,memory=0,hg=0,db=0,fg=0,pair_locked_smooth=False,clipped_dimer=False,fast_low=False,high_input=None,high_output=None,high_chart=None,dc=None,degree=3,low_cache=None,split=1,tilt=False,msplit=1,integer=False,shift=False):
    assert m%(2*b)==0 and m%(2*t)==0 and cm%(2*t)==0
    assert not memory or b%memory==0
    assert not hg or (m%hg==0 and hg%(2*t)==0)
    assert not db or m%(3*db)==0
    assert not fg or (hg and hg%fg==0 and fg%(2*t)==0)
    dc=dc or t
    assert dc>0 and m%(2*dc)==0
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
    if clipped_dimer:
        ss=[ceil_power(F(j,6*m),e.numerator,e.denominator,Q) for j in range(2*m+1)]
        dif=[(v-u)/e for u,v in zip(ss,ss[1:])]
        data+= [max(0,(Q*d-1/e).__floor__()) for d in dif]+[ceil_fraction(Q*d+1/e) for d in dif]
    tag=[str(c),t,bool(db),pair_locked_smooth]
    if high_chart:
        assert F(3,5)<=c<F(9,10) and t==6 and db and pair_locked_smooth and not high_input
        hdata=json.loads(Path(high_chart).read_text())
        assert hdata["Q"]==Q and hdata["types"]==6
        hr=hdata["composite_rows"]
        assert len(hr)==6 and all(len(v)==len(hdata.get("profiles") or list(range(20))) and all(isinstance(x,int) and x>=0 for x in v) for v in hr)
        if c>F(3,5):
            _,upper=interval(F(9,10),10000,9,omega_cells(10000,9),euler_box())
            assert upper<-1 and upper/(1+upper)<=21
            hr=[[inflate(x,c) for x in row] for row in hr]
        data+=[max(v) for v in hr]
    elif high_input:
        assert db and pair_locked_smooth
        saved=json.loads(Path(high_input).read_text())
        assert saved["tag"]==tag and len(saved["values"])==t
        data+=saved["values"]
    assert degree==3 or (fast_low and 4<=degree<=8)
    if split>1:
        assert high_chart and fast_low and 2<=split<=8
        data+=prime_classes(c,b,split,max(7,degree),tilt,integer,shift)
    if msplit>1:
        assert memory and high_chart and fast_low and 2<=msplit<=8
        data+=memory_classes(c,b,memory,msplit,max(7,degree),tilt,integer,shift)
    cache_tag=""
    if low_cache:
        assert high_chart and fast_low and clipped_dimer
        digest=hashlib.sha256((HERE/"locked_transfer.cpp").read_bytes()+(HERE/"quotient_low.hpp").read_bytes()).hexdigest()
        cache_tag=json.dumps([str(c),m,b,t,memory,db,dc,degree,split,tilt,msplit,integer,shift,digest])
    if low_cache and Path(low_cache).is_file():
        with gzip.open(low_cache,"rt") as f:
            assert f.readline().strip()==cache_tag
            rows=f.read()
        logs="reused matching low grid"
    else:
        out=run([exe,*(["--pair-locked-smooth"] if pair_locked_smooth else []),*(["--clip-dimer"] if clipped_dimer else []),*(["--fast-low"] if fast_low else []),*(["--inherited-high"] if high_input or high_chart else []),*(["--dimer-types",str(dc)] if dc!=t else []),*(["--low-degree",str(degree)] if degree!=3 else []),*(["--prime-split",str(split)] if split>1 else []),*(["--tilted-pairs"] if tilt else []),*(["--memory-split",str(msplit)] if msplit>1 else []),*(["--integer-pairs"] if integer else []),*(["--shift-heavy"] if shift else [])],
                input=" ".join(map(str,data)),text=True,capture_output=True,check=True)
        rows=out.stdout
        logs=out.stderr.strip()
        if low_cache:
            with gzip.open(low_cache,"wt",compresslevel=2) as f:f.write(cache_tag+"\n"+rows)
    M=[list(map(int,row.split())) for row in rows.splitlines()]
    if high_chart:
        groups=grid_groups(hdata,b,memory,db,dc)
        assert len(groups)==len(M) and all(groups)
        for i,row in enumerate(hr):M[i]=[max(row[j] for j in ids) for ids in groups]
    if high_output:
        assert db and pair_locked_smooth and all(len(set(row))==1 for row in M[:t])
        Path(high_output).write_text(json.dumps({"tag":tag,"values":[row[0] for row in M[:t]]})+"\n")
    S=10**30 if high_chart else Q
    f=[S]*len(M)
    dot=lambda ms,fs:[sum(a*z for a,z in zip(row,fs)) for row in ms]
    if high_chart:
        M=[[(j,a) for j,a in enumerate(row) if a] for row in M]
        dot=lambda ms,fs:[sum(a*fs[j] for j,a in row) for row in ms]
    for _ in range(28):
        y=dot(M,f)
        f=[max(1,x*S//max(y)) for x in y]
    bound=max(F(x,Q*y) for x,y in zip(dot(M,f),f))
    print("sum of upper composite-bin masses:",sum(cms)/Q)
    print(logs)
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
    ap.add_argument("--clip-dimer",action="store_true")
    ap.add_argument("--fast-low",action="store_true")
    ap.add_argument("--high-input")
    ap.add_argument("--high-output")
    ap.add_argument("--high-chart")
    ap.add_argument("--dimer-types",type=int)
    ap.add_argument("--low-degree",type=int,default=3)
    ap.add_argument("--low-cache")
    ap.add_argument("--prime-split",type=int,default=1)
    ap.add_argument("--tilted-pairs",action="store_true")
    ap.add_argument("--memory-split",type=int,default=1)
    ap.add_argument("--integer-pairs",action="store_true")
    ap.add_argument("--shift-heavy",action="store_true")
    ap.add_argument("--exe")
    ap.add_argument("--require",action="store_true")
    a=ap.parse_args()
    with TemporaryDirectory() as td:
        exe=a.exe or str(Path(td)/"locked")
        if not a.exe:run(["g++","-O3","-std=c++20",str(HERE/"locked_transfer.cpp"),"-o",exe],check=True)
        res=verify(a.c,a.grid,a.bins,a.types,a.moment_grid,a.cap_grid,exe,a.memory,a.third,a.dimer_bins,a.fourth,a.pair_locked_smooth,a.clip_dimer,a.fast_low,a.high_input,a.high_output,a.high_chart,a.dimer_types,a.low_degree,a.low_cache,a.prime_split,a.tilted_pairs,a.memory_split,a.integer_pairs,a.shift_heavy)
    if a.require:assert res<2
