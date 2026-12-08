from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory

from independent_budget import liftable,partitions
from quotient_checks import offer
from locked_transfer import prime_classes

PHI=[Q(x,40) for x in (41,42,43,44,46,48,50,52,54)]


@cache
def marked(h,b):
    p=4*h*b;t=h+b
    if 2*t>1 or (2*h+t<=1 and t<Q(5,12)):return p
    integer=1/Q(max(k*((1-k*h)//b) for k in range(1,5) if k*h+b<=1))
    if h>=Q(7,16):return integer
    K=(1-2*h)//b-1
    multi=p/(1-(h-b)**2)
    if t>=Q(5,12):
        multi=p*max(rho for l,rho in ((Q(5,12),Q(7,6)),(Q(7,16),Q(4,3)),(Q(9,20),Q(7,5)),(Q(15,32),Q(3,2))) if l<=t)
    if K<1:return min(integer,multi)
    coord=max([p]+[4*h*(b/f+(1-f+h*(f-1/f**2))/(K*f**2)) for f in PHI])
    load=integer
    for k in range(1,K+1):
        terms=[p]
        for f in PHI:
            z=f-(f-1)/(h+k*b)
            if z*f*f>1:terms.append((1-1/(z*f*f))/k+p*z/f**2)
        load=min(load,max(terms))
    return min(integer,multi,max(coord,load))


def price(es,m):
    s=m-sum(es);a=sorted(x for x in es if x<=s);r=s+sum(a)
    p=offer(es,m)
    if len(a)!=2 or sum(a)>s:return p
    return max(p,marked(Q(a[1],r),Q(a[0],r)))


def check():
    groups=bonuses=0
    for m in (18,23,29):
        for donor in partitions(m):
            k=Counter(donor);rows=defaultdict(list)
            for d in range(1,len(k)+1):
                for es in combinations(k,d):
                    w=price(es,m)
                    bonuses+=w>offer(es,m)
                    rows[sum(es)].append((es,w*prod(k[i] for i in es)))
            for vals in rows.values():
                groups+=1
                if sum(q for _,q in vals)<=1:continue
                for r in range(1,len(vals)+1):
                    for ss in combinations(vals,r):
                        if sum(q for _,q in ss)>1:assert not liftable([set(e) for e,_ in ss])
    h,b=Q(36,100),Q(7,100)
    assert marked(h,b)>4*h*b
    for j in range(1,16):
        q=prime_classes(Q(3,5),24,4,7,j%2)
        assert all(sum(q[k:k+4])<=10**12 for k in range(0,len(q),4))
    print("finite donor layers",groups,"improved tagged incidences",bonuses,".36/.07 offer",marked(h,b))


def native():
    c=2048;r=Random(916)
    samples=[(r.randrange(535,1010),r.randrange(1,275)) for _ in range(2300)]
    samples=[(h,b) for h,b in samples if 2*(h+b)<=c and (3*h+b>c or 12*(h+b)>=5*c)]
    inp="\n".join(f"{c} {h} {h} 1 1 {b} 1 {b} {b}" for h,b in samples)
    with TemporaryDirectory() as td:
        exe=Path(td)/"probe"
        run(["g++","-O3","-std=c++20",str(Path(__file__).with_name("locked_transfer.cpp")),"-o",exe],check=True)
        out=run([exe,"--tilted-pairs","--low-probe"],input=inp,text=True,capture_output=True,check=True)
    hit=0
    for (h,b),n in zip(samples,map(int,out.stdout.split()),strict=True):
        H,B=Q(h,c),Q(b,c)
        p=marked(H,B);s=1+offer((h,),c)
        assert Q(n,10**12)>=1/(s*(1+p))
        hit+=Q(n,10**12)<1/(s*(1+4*H*B))
    assert hit>100
    print("native pair table lower enclosure",len(samples),"improved",hit)


def balanced():
    for t,n,claim in [(Q(5,12),32,Q(7,6)),(Q(7,16),64,Q(4,3)),
                      (Q(9,20),32,Q(7,5)),(Q(15,32),32,Q(3,2))]:
        bounds=[]
        for i in range(n):
            lo=2*t+(1-2*t)*i/n;hi=2*t+(1-2*t)*(i+1)/n
            P=(hi-t)**2+t*t
            vs=[Q(1)]
            for j in range(101,351,3):
                f=Q(j,100);theta=f-(f-1)/lo
                if theta>0 and theta**2*f>1:vs.append(1/f+(1-1/(theta**2*f))/P)
            bounds.append(max(vs))
        assert min(bounds)>=claim
        print("two-class exact lower",t,min(bounds),">=",claim)


if __name__=="__main__":check();native();balanced()
