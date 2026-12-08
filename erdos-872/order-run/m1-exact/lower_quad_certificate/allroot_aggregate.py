from math import floor
from sys import argv


def group_key(row,pg,dg,da,tg,ta,tb,qz,q3,q2,q1):
    def idx(z,n):return max(0,min(n-1,floor(n*z)))
    j,ul,uh,al,ah,bl,bh,cl,ch,dl,dh,m=row
    u=(ul+uh)/2e9;a=(al+ah)/2e9;b=(bl+bh)/2e9
    if dh:
        a0=[(row[q]+row[q+1])/2e9 for q in (3,5,7,9)]
        a0=[x*(1-u)/sum(a0) for x in a0];R=1;t=[]
        for x in a0:t.append(R/x);R-=x
        return (j,idx(t[3]-1,qz),*(idx((t[k]-2)/max(1e-12,t[k+1]-1),n)
                                   for k,n in zip((2,1,0),(q3,q2,q1))))
    if ch:
        l=(1-u)/3;w=min(.5,1-3*u)-l;bl0=(1-u-a)/2;wh=min(a,(1-a)/2,1-2*u-a)-bl0
        return (j,idx(4*u,tg),idx((a-l)/max(1.e-20,w),ta),idx((b-bl0)/max(1.e-20,wh),tb))
    if bh:
        l=(1-u)/2;w=min(.5,1-2*u)-l
        return (j,idx(3*u,dg),idx((a-l)/max(1.e-20,w),da))
    return j,idx((2*u)**(1/3),pg)


def aggregate(src,dst,pg,dg,da,tg,ta,tb,qz,q3,q2,q1):
    groups={}
    with open(src) as f:
        next(f)
        for line in f:
            row=list(map(int,line.split()));m=row[-1]
            key=group_key(row,pg,dg,da,tg,ta,tb,qz,q3,q2,q1)
            if key not in groups:groups[key]=row;continue
            z=groups[key]
            for k in range(1,11,2):z[k]=min(z[k],row[k]);z[k+1]=max(z[k+1],row[k+1])
            z[-1]+=m
    with open(dst,"w") as f:
        print(len(groups),file=f)
        for z in groups.values():print(*z,file=f)


if __name__=="__main__":
    aggregate(argv[1],argv[2],*map(int,argv[3:]))
