from pathlib import Path
from sys import argv
from os import getenv
from fractions import Fraction as F


def build(inp,dst,maximum,grids,chart=None):
    def idx(z,n):return max(0,min(n-1,int(n*z)))
    def key(r,args,d):
        if r==1:return (r,idx(args[0],d[0]))
        if r==2:return (r,idx(args[0],d[1]),idx(args[1],d[2]))
        if r==3:return (r,*(idx(x,n) for x,n in zip(args,d[3:6])))
        return (r,*(idx(x,n) for x,n in zip(args,d[6:10])))
    fs={};gs={};ts={};out=[];fy={};tz={};pw=float(getenv("M1_UPPER_PRIME_POWER",1/3))
    tail=int(getenv("M1_FINE_TAIL_SINGLETON","0"));assert tail in (0,1,2,3,4,5,6)
    drow=0;Q=10**9
    dg,da=map(int,getenv("M1_DIMER_GEOMETRY","1024,32").split(","))
    def slack(z,num):
        i,j=divmod(num,da);l,h=F(i,3*dg),F(i+1,3*dg);sl,sr=F(j,da),F(j+1,da)
        assert z[1]==int(Q*l) and z[2]==(Q*h).__ceil__()
        A,B=(F(0),F(1,2)) if h<=F(1,4) else (F(1,2),F(-3,2))
        def axis(u,s,sign):return (1-u)/2+sign*s*(A+B*u)
        out=[]
        for sign,lim in [(1,2),(-1,3)]:
            coords=[axis(u,s,sign) for u in (l,h) for s in (sl,sr)]
            ii=3 if sign==1 else 5
            assert z[ii]==int(Q*min(coords)) and z[ii+1]==(Q*max(coords)).__ceil__()
            for k in range(1,lim+1):
                bounds=[]
                for s in (sl,sr):
                    for u in (l,h):
                        con=1-k*(F(1,2)+sign*s*A);lin=F(k,2)-sign*s*B*k
                        bounds.append(con/u+lin if u else lin if con==0 else (10**7 if con>0 else 0))
                out.append(max(0,min(10**7*Q,(max(bounds)*Q).__ceil__())))
        return out
    def cover(d,key,r,z):
        if key not in d:d[key]=[r,z[1],z[2],z[3],z[4]]
        else:
            b=d[key]
            for i in (1,3):b[i]=min(b[i],z[i]);b[i+1]=max(b[i+1],z[i+1])
    with open(inp) as f:
        next(f)
        for line in f:
            z=list(map(int,line.split()))
            u=(z[1]+z[2])/2e9; aa=[(z[j]+z[j+1])/2e9 for j in range(3,len(z)-1,2) if z[j+1]]
            r=len(aa)
            if r>maximum:continue
            a=aa[0];b=aa[1] if r>1 else 0
            if r==1:args=((2*u)**pw,)
            elif r==2:
                l=(1-u)/2;w=min(.5,1-2*u)-l;args=(3*u,(a-l)/max(1.e-20,w))
            elif r==3:
                l=(1-u)/3;w=min(.5,1-3*u)-l;bl=(1-u-a)/2;bw=min(a,(1-a)/2,1-2*u-a)-bl
                args=(4*u,(a-l)/max(w,1.e-20),(b-bl)/max(1.e-20,bw))
            else:
                aa=[x*(1-u)/sum(aa) for x in aa];tsize=[];R=1.
                for a0 in aa:tsize.append(R/a0);R-=a0
                args=(tsize[3]-1,*[(tsize[j]-2)/max(1.e-20,tsize[j+1]-1) for j in (2,1,0)])
            t0=key(r,args,grids[2]);t=ts.setdefault(t0,len(ts))
            g0=(t,key(r,args,grids[1]));g=gs.setdefault(g0,len(gs))
            f0=(g,key(r,args,grids[0]));j=fs.setdefault(f0,len(fs))
            if chart:cover(fy,j,r,z);cover(tz,t,r,z)
            costs=z[3:-1:2]+[0]*4
            bounds=(z[2],*(z[4:-1:2]+[0]*4)[:4]) if tail in (1,2) else ()
            if r==2 and tail in (3,6):
                bounds=slack(z,drow);drow+=1
            out.append((j,g,t,r,z[1],*costs[:4],z[-1],*bounds))
    with open(dst,"w") as f:
        if tail in (3,6):assert drow==dg*da
        print(len(fs),len(gs),len(ts),len(out),tail,file=f)
        for z in out:print(*z,file=f)
        if chart:
            from hybrid_chart import emit
            assert maximum in (2,4)
            radii=[b[2] for _,b in sorted(fy.items())]+[-(-10**9//(maximum+2))]*6
            ntp=emit(f,fy,tz,Path(chart[0]),chart[1],maximum,Path(chart[2]) if len(chart)>2 else None)
            d=F(getenv("M1_UPPER_MELLIN_DELTA","0"));assert 0<=d<F(1,10)
            extra=[F(x) for x in getenv("M1_EXTRA_MELLIN_DELTAS","").split(",") if x]
            assert all(0<v<F(1,10) for v in extra)
            if d or extra:
                from dimer_sign_row import L,lower_log
                if ntp:radii[-6:]=[10**9//4]*(ntp+6)
                def factor(v,amount):
                    z=amount*F(lower_log(10**9,v),L)
                    return (10**12/(1+z+z*z/2)).__ceil__()
                print(*(factor(v,d) for v in radii),file=f)
                if extra:
                    print(len(extra),file=f)
                    for amount in extra:print(*(factor(v,amount) for v in radii),file=f)


if __name__=="__main__":
    build(argv[1],argv[2],int(argv[3]),[list(map(int,g.split(","))) for g in argv[4:7]],argv[7:])
