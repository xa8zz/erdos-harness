from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from sys import argv

from dimer_sign_inputs import MS, PS, Q, ceil, floor
from multi_sign_inputs import powerer


def build(policy,c,oldfine,oldagg,fine,agg,grids,coarse,tight=False,upper=False,indexed=False):
    head=list(map(int,Path(policy).read_text().splitlines()[0].split()))
    nb,gap,cp,cd,ca,nh,ct,cs,cb,c4,k4=head
    base=cp+cd*ca+ct*cs*cb;e=1-F(c);pw=powerer(e)
    nz,n3,n2,n1=grids
    assert nz%c4==n3%k4==0
    @lru_cache(None)
    def dens(tup):
        t=F(tup,1024);x=1-1/t
        return F(pw(x),PS)/(t-1)
    @lru_cache(None)
    def gdown(index):
        t=F(index,1024)
        return F(pw(1-1/t),PS)
    @lru_cache(None)
    def denup(index):
        t=F(index,1024)
        return F(pw(1-1/t)+1,PS)/(t-1)
    fine4=[];bins={}
    for iz in range(nz):
        z,v=F(iz,nz),F(iz+1,nz)
        trlo,trhi=1+z,1+v
        m=F(v*pw(v)-z*(pw(z)+1),PS)/(1+e)*F(pw(1/trhi),PS)/(n1*n2*n3)
        if m<=0:continue
        if tight:
            M=F(v*pw(v)-z*(pw(z)+1),PS)/(1+e)
            MH=F(v*(pw(v)+1)-z*pw(z),PS)/(1+e)
            ezl=max(z,F(v*v*pw(v)-z*z*(pw(z)+1),PS)/(2+e)/MH)
            ezh=min(v,F(v*v*(pw(v)+1)-z*z*pw(z),PS)/(2+e)/M)
            jbase=M*F(pw(1/(1+ezh)),PS)/(n1*n2*n3)
        for iss in product(range(n3),range(n2),range(n1)):
            lo=[trlo];hi=[trhi]
            mass=m
            if tight:ml=[1+ezl];mh=[1+ezh]
            for j,n in zip(iss,(n3,n2,n1)):
                if not tight and len(lo)>1:mass*=lo[0]-1
                tlo=2+(lo[0]-1)*F(j,n);thi=2+(hi[0]-1)*F(j+1,n)
                lo.insert(0,tlo);hi.insert(0,thi)
                if tight:
                    mg=F(2*j+1,2*n)
                    ml.insert(0,2+(ml[0]-1)*mg);mh.insert(0,2+(mh[0]-1)*mg)
                else:mass*=dens(ceil(1024*thi))
            if tight:
                mass=jbase*dens(ceil(1024*mh[0]))
                for j in (1,2):
                    da,db=gdown(floor(1024*lo[j])),gdown(floor(1024*hi[j]))
                    s=(ml[j]-lo[j])/(hi[j]-lo[j])
                    mass/=((1-s)/da+s/db)
            if upper:
                mass=F(v*(pw(v)+1)-z*pw(z),PS)/(1+e)*F(pw(1/trlo)+1,PS)/(n1*n2*n3)
                mass*=denup(floor(1024*lo[0]))
                for j in (1,2):mass*=gdown(ceil(1024*hi[j]))+F(1,PS)
            mi=ceil(MS*mass) if upper else floor(MS*mass)
            if mi<=0:continue
            Rl=Rh=F(1);limits=[]
            for a,b in zip(lo,hi):
                limits.extend((floor(Q*Rl/b),ceil(Q*Rh/a)))
                Rl*=1-1/a;Rh*=1-1/b
            j=base+(iz*c4//nz)*k4+iss[0]*k4//n3
            row=[j,floor(Q*Rl),ceil(Q*Rh),*limits,mi]
            fine4.append([iz,*iss,*row] if indexed else row)
            if indexed:continue
            key=(j,*(h*k//n for h,k,n in zip((iz,*iss),coarse,grids)))
            if key not in bins:bins[key]=row[:];continue
            out=bins[key]
            for k in range(1,11,2):out[k]=min(out[k],row[k]);out[k+1]=max(out[k+1],row[k+1])
            out[-1]+=mi
    if indexed:
        with open(fine,"w") as out:
            print(len(fine4),file=out)
            for row in fine4:print(*row,file=out)
        return
    for src,dst,extra in [(oldfine,fine,fine4),(oldagg,agg,bins.values())]:
        with open(src) as inp, open(dst,"w") as out:
            print(int(next(inp))+len(extra),file=out)
            for line in inp:
                row=line.split();print(*row[:-1],0,0,row[-1],file=out)
            for row in extra:print(*row,file=out)


if __name__=="__main__":
    build(*argv[1:7],tuple(map(int,argv[7:11])),tuple(map(int,argv[11:15])),len(argv)>15,len(argv)>16)
