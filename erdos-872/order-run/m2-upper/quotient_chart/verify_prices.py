from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from math import floor,ceil,prod

Q=10**12
D=1<<30
P=Path(__file__).resolve().parent


def offer(xs):
    s=1-sum(xs)
    a=[x for x in sorted(xs) if x<=s]
    R=s+sum(a)
    if not a:return F(1)
    if len(a)==1:return F(1,R//a[0])
    if a[0]+a[1]>s:return F(1,1+s//a[0])
    return (len(a)/R)**len(a)*prod(a)


def survival(fs,heads,K,known):
    ans=F(1)
    for k in range(1,len(fs)+1):
        for S in combinations(range(len(fs)),k):
            if all(j in S for j in range(heads)):continue
            a=[fs[j] for j in S]
            g=offer(a) if max(S)<known else k**k*prod(a) if k<=K else 0
            ans/=1+g
    return ans


def root(rank,v,x,coords):
    s=x/(3+v)
    a=[(1-(1-v)*s)/2,(1-(1+v)*s)/2]
    for z in coords[:rank-2]:
        L=a[0]/(1+a[0])
        h=L+(F(1,2)-L)*z
        a=[h,*[(1-h)*u for u in a]]
        s*=1-h
    assert s>0 and sum(a)+s==1 and s<a[-1]
    assert all(2*a[i]+sum(a[:i])<=1 for i in range(rank-1))
    assert a==sorted(a,reverse=True)
    return a,s


def check(exe):
    top=[F(1,9),F(2,5),F(7,8)]
    profiles=[(F(4,15),F(1,3),True,[F(3,10),F(1,4),F(1,5),F(1,7),F(3,28)]),
              (F(1,3),F(5,12),False,[F(5,13),F(4,13),F(3,13),F(1,13)]),
              (F(3,4),F(9,10),False,[F(5,6),F(1,12),F(1,12)]),
              (F(1,2),F(5,8),False,[F(7,12),F(1,4),F(1,6)])]
    lines=[]; bounds=[]
    for rank,v,x,h0,h1,profile,eps,K in product([3,4],top,top,top,top[:2],profiles,[F(0),F(1,40)],[3,5]):
        a,u=root(rank,v,x,[h0,h1]);l,h,high,p=profile
        assert sum(p)==1 and l<=p[0]<=h and all(z<=p[0] for z in p[1:])
        if high:assert max(p[1:])<=(1-p[0])/2
        b=[]
        for z in [*a,u]:b.extend([floor(D*max(0,z-eps)),ceil(D*(z+eps))])
        lines.append(' '.join(map(str,[rank,K,2,*b,floor(D*l),ceil(D*h),int(high)])))
        bounds.append(survival([*a,*[u*z for z in p]],rank,K,rank+1))
    out=run([exe,'--probe'],input='\n'.join(lines),text=True,capture_output=True,check=True)
    gaps=[F(int(v),Q)-s for v,s in zip(out.stdout.splitlines(),bounds,strict=True)]
    assert min(gaps)>=0,(float(min(gaps)),gaps.index(min(gaps)))
    print(f'{len(gaps)} exact profile cases: minimum directed gap {float(min(gaps)):.12g}')

if __name__=='__main__':
    with TemporaryDirectory() as td:
        exe=Path(td)/"rankN"
        run(["g++","-O3","-std=c++20",str(P/"rankN.cpp"),"-o",exe],check=True)
        check(exe)
