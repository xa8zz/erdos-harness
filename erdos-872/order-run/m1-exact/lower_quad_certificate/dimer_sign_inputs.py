from fractions import Fraction as F
from functools import lru_cache
from sys import argv


Q=10**9
MS=10**16
PS=10**24


def floor(z):
    return z.numerator//z.denominator


def ceil(z):
    return -floor(-z)


@lru_cache(maxsize=None)
def pw(x):
    n=PS**100*x.numerator**39//x.denominator**39
    a,b=0,PS
    while a<b:
        m=(a+b+1)//2
        if m**100<=n:a=m
        else:b=m-1
    return a


def main(proposal,pg,dg,ag,path):
    nb,gap,cp,cd,ca=map(int,open(proposal).readline().split()[:5])
    assert pg%cp==dg%cd==ag%ca==0 and dg%4==0
    cells=[]
    def add(cat,u,v,al,ah,bl,bh,m):
        mi=floor(MS*m)
        if mi>0: cells.append((cat,floor(Q*u),ceil(Q*v),floor(Q*al),ceil(Q*ah),floor(Q*bl),ceil(Q*bh),mi))
    for i in range(pg):
        u,v=F(i**3,2*pg**3),F((i+1)**3,2*pg**3)
        m=F(100*(pw(v)-pw(u)-1),39*PS)/(1-u)
        add(i*cp//pg,u,v,1-v,1-u,0,0,m)
    for i in range(dg):
        u,v=F(i,3*dg),F(i+1,3*dg)
        rat=min(F(1,2),(1-3*v)/(2*v))
        integral=(v*pw(v)-u*(pw(u)+1))*F(100,139*PS)
        for j in range(ag):
            vals=[]
            for t in (u,v):
                lo,hi=(1-t)/2,min(F(1,2),1-2*t)
                for z in (F(j,ag),F(j+1,ag)):
                    a=lo+(hi-lo)*z;vals.append((a,1-t-a))
            al,ah=min(a for a,b in vals),max(a for a,b in vals)
            bl,bh=min(b for a,b in vals),max(b for a,b in vals)
            m=integral*rat/(ag*ah*bh)
            add(cp+(i*cd//dg)*ca+j*ca//ag,u,v,al,ah,bl,bh,m)
    with open(path,"w") as out:
        print(len(cells),file=out)
        for c in cells:print(*c,file=out)


if __name__=="__main__":
    main(argv[1],int(argv[2]),int(argv[3]),int(argv[4]),argv[5])
