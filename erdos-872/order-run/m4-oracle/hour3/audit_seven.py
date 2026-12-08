from fractions import Fraction as F
from itertools import combinations
from math import ceil,prod
from pathlib import Path
import subprocess
import sys


Q=1<<37


def rootfloor(lhs,den,power,hi):
    lo=0
    while hi>lo+1:
        m=(lo+hi)//2
        if m**power*den<=lhs:lo=m
        else:hi=m
    return lo


def primitives(g,c):
    n,z=(1-c).as_integer_ratio();factor=Q**z;den=g**n
    return [rootfloor(factor*i**n,den,z,Q+1) for i in range(g+1)]


def cap_table(T,c,cl,cu):
    x=primitives(T,c);left=[0]*(T+1);right=[0]*(T+1);p,q=(1-c).as_integer_ratio()
    j=T//2;left[j]=int(cl*Q);right[j]=ceil(cu*Q)
    def mass(i):
        h,l=x[T-i],x[T-i-1]
        return max(0,(h-l-1)*q//p),ceil(F((h-l+1)*q,p))
    for i in range(j,T):
        l,h=mass(i)
        left[i+1]=left[i]+l*T//(i+1)
        right[i+1]=right[i]+ceil(F(h*T,i))
    for i in range(j-1,0,-1):
        l,h=mass(i);jl=i*T//(T-i);jh=ceil(F((i+1)*T,T-i-1))
        minval=left[jl]if jl>i else 0
        left[i]=max(0,left[i+1]-ceil(F(h*T*right[jh],Q*i)))
        right[i]=right[i+1]-(l*T*minval//(Q*(i+1)))
        assert left[i]<=right[i]
    return left


def bound(exe,g,k,c,T):
    moments=subprocess.check_output([sys.executable,str(Path(__file__).with_name("audit_buchstab.py")),
                                     "16","24","4","39",str(c)],text=True)
    cl,cc=next(tuple(map(F,row.split()[1:])) for row in moments.splitlines() if row.startswith("M-I "))
    assert 0<cl<cc
    cu=F(1651,1000)if c==F(7,12)else F(169249,100000)
    assert cc<cu
    smooth=(F(1,2),F(1,4),F(1,8),F(1,8))
    h=prod(1/(1+j**j*prod(xs))for j in (1,2,3)for xs in combinations(smooth,j))
    us=primitives(g,c)[:g//2+1]
    masses=[ceil((r+1-l)/(1-c))for l,r in zip(us,us[1:])]
    vals=masses+[int(Q*h),ceil(Q*h),ceil(Q*cu),T]
    if T:
        p,q=c.as_integer_ratio()
        vals+=cap_table(T,c,cl,cc)
        vals+=[0]+[rootfloor(Q**q*g**p,i**p,q,Q*g+1)for i in range(1,g+1)]
    input_text="\n".join(map(str,vals))+"\n"
    raw=subprocess.run([exe,str(g),str(k)],input=input_text,text=True,stdout=subprocess.PIPE,check=True)
    M=[list(map(int,line.split()))for line in raw.stdout.splitlines()]
    assert len(M)==k+1 and all(len(r)==k+1 for r in M)
    v=[1]*(k+1)
    for _ in range(60):
        w=[sum(a*b for a,b in zip(row,v))for row in M];v=[max(1,b*10**12//max(w))for b in w]
    ratios=[F(sum(a*b for a,b in zip(row,v)),Q*v[i])for i,row in enumerate(M)]
    worst=max(ratios);idx=ratios.index(worst)
    print("grid/bins",g,k,"c",c,"capgrid",T,"H4",h,"strict upper on total composite moment",cu)
    print("integer positive witness",",".join(map(str,v)))
    print("worst row",idx,"max ratio",worst,"≈",float(worst),"strict",worst<2,flush=True)
    return worst


if __name__=="__main__":
    assert bound(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),F(sys.argv[4])if len(sys.argv)>4 else F(7,12),int(sys.argv[5])if len(sys.argv)>5 else 0)<2
