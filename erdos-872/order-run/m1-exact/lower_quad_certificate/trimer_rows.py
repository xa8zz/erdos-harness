from fractions import Fraction as F
from math import isqrt
from sys import argv

from dimer_sign_row import H2, L, MS, Q, lower_log


def check(policy,cost,show=True,credit=None):
    with open(policy) as f:
        head=list(map(int,f.readline().split()))
        nb,gap,cp,cd,ca,nh,ct,cs,cb=head[:9]
        c4,k4=head[9:11] if len(head)>9 else (0,0)
        K=[list(map(int,r.split())) for r in f]
    with open(cost) as f:
        mass=list(map(int,f.readline().split()))
        costs=[list(map(int,r.split())) for r in f]
    base=cp+cd*ca;b4=base+ct*cs*cb;cats=b4+c4*k4;ages=max(1,gap)+1;ns=ages*nb*nh
    assert len(K)==ns and len(mass)==cats and len(costs)==ages*nh
    if credit is not None:
        with open(credit) as f:bonus=list(map(int,f.readline().split()))
        assert len(bonus)==cats
    else:bonus=[0]*cats
    assert all(len(r)==cats and min(r)>=0 and sum(r)>0 for r in K)
    assert all(not any(r[cp:]) for s,r in enumerate(K) if s//nh//nb<gap)
    sizes=[]
    for j in range(cats):
        if j<cp:sizes.append((1,F((j+1)**3,2*cp**3),j*nb//cp))
        elif j<base:sizes.append((2,F((j-cp)//ca+1,3*cd),(j-cp)//ca*nb//cd))
        elif j<b4:sizes.append((3,F((j-base)//(cs*cb)+1,4*ct),(j-base)//(cs*cb)*nb//ct))
        else:
            kk=(j-b4)//k4
            sizes.append((4,F(kk+1,4*c4+kk+1),kk*nb//c4))
    sums=list(map(sum,K));P=[];rew=[];rates=[[] for _ in range(3 if c4 else 2)];mx=[-10**30]*3
    for s,rr in enumerate(K):
        aa=s//nh//nb*nh+(s//nh%nb)*nh//nb
        p=[0]*ns;rw=0;by=[0]*len(rates);dr=[0,0,0];tt=sums[s]
        for j,w in enumerate(rr):
            if not w:continue
            rank,u,ub=sizes[j]
            n=((min(ages-1,aa//nh+1) if rank==1 else 0)*nb+ub)*nh+aa%nh
            l=costs[aa][j]*(L//Q);p[n]+=w
            rw+=w*(lower_log(mass[j]*tt,MS*w)+bonus[j]-l-H2)
            if rank>1:by[rank-2]+=w*L
            if show:
                dr[0]+=w*3**rank*(-(-L*u.numerator//u.denominator))
                dr[1]+=w*2**rank*(isqrt(L*L*u.numerator//u.denominator)+1)
                dr[2]+=w*(rank*H2-lower_log(u.denominator,u.numerator)+l)
        P.append(p);rew.append(rw//tt)
        for j in range(len(rates)):rates[j].append(by[j]//tt)
        for j in range(3):mx[j]=max(mx[j],-(-dr[j]//tt))
    active={n for p in P for n,v in enumerate(p) if v}
    assert active
    for rev in (0,1):
        seen={min(active)}
        while True:
            nxt=seen|{n for n in active if any((P[n][s] if rev else P[s][n]) for s in seen)}
            if nxt==seen:break
            seen=nxt
        assert seen==active
    assert any(P[s][s] for s in active)
    def interval(v):
        h=[0.]*ns
        for _ in range(140):
            hh=[v[s]+sum(w*x for w,x in zip(P[s],h))/sums[s] for s in range(ns)]
            h=[v1-hh[-1] for v1 in hh]
        h=list(map(round,h))
        z=[sum(w*x for w,x in zip(P[s],h)) for s in range(ns)]
        return (min(v[s]+z[s]//sums[s]-h[s] for s in active),
                max(v[s]-(-z[s]//sums[s])-h[s]+1 for s in active))
    r=interval(rew)[0]
    if show:
        print("max row 3^rank u, 2^rank sqrt(u), end log:",*[v/L for v in mx])
        for i,v in enumerate(rates):print("stationary rate",2+i,*[x/L for x in interval(v)])
        print("directed log surplus",f"{r}/{L}","pressure >=",f"{2*L+2*r}/{L}")
    return r


if __name__=="__main__":
    check(argv[1],argv[2],True,argv[3] if len(argv)>3 else None)
