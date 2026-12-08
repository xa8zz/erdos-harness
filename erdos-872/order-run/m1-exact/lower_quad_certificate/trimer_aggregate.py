from math import floor
from sys import argv


def aggregate(src,dst,pg,dg,da,tg,ta,tb):
    groups={}
    with open(src) as f:
        next(f)
        for line in f:
            row=list(map(int,line.split()))
            j,ul,uh,al,ah,bl,bh,cl,ch,m=row
            u=(ul+uh)/2e9;a=(al+ah)/2e9;b=(bl+bh)/2e9
            def idx(z,n):
                return min(n-1,max(0,floor(z*n)))
            if ch:
                lo=(1-u)/3;w=min(.5,1-3*u)-lo
                l=(1-u-a)/2;h=min(a,(1-a)/2,1-2*u-a)
                key=(j,idx(4*u,tg),idx((a-lo)/max(1.e-20,w),ta),
                     idx((b-l)/max(1.e-20,h-l),tb))
            elif bh:
                l=(1-u)/2;w=min(.5,1-2*u)-l
                key=(j,idx(3*u,dg),idx((a-l)/max(1.e-20,w),da))
            else:key=(j,idx((2*u)**(1/3),pg))
            if key not in groups:groups[key]=row;continue
            z=groups[key]
            for k in range(1,9,2):z[k]=min(z[k],row[k]);z[k+1]=max(z[k+1],row[k+1])
            z[-1]+=m
    with open(dst,"w") as f:
        print(len(groups),file=f)
        for row in groups.values():print(*row,file=f)


if __name__=="__main__":
    aggregate(argv[1],argv[2],*map(int,argv[3:]))
