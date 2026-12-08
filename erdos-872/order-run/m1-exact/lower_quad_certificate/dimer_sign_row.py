from functools import lru_cache
from fractions import Fraction as F
from math import isqrt
from sys import argv


L=10**14
Q=10**9
MS=10**16


def lognorm(n,d):
    a,b=n-d,n+d
    lo=sum(2*L*a**k//(b**k*k) for k in range(1,34,2))
    # v<=1/3; omitted 2*v^35/[35(1-v²)] < 1/L
    assert 18*L<8*35*3**35
    return lo,lo+18


L2,H2=lognorm(2,1)


@lru_cache(maxsize=None)
def lower_log(n,d):
    k=n.bit_length()-d.bit_length()
    if k>=0:
        d<<=k
    else:
        n<<=-k
    if n<d:n*=2;k-=1
    assert d<=n<2*d
    return lognorm(n,d)[0]+k*(L2 if k>=0 else H2)


def check(policy,cost,verbose=False):
    with open(policy) as f:
        header=list(map(int,f.readline().split()))
        nb,gap,cp,cd,ca=header[:5];nh=header[5] if len(header)>5 else 1
        K=[list(map(int,r.split())) for r in f]
    with open(cost) as f:
        mass=list(map(int,f.readline().split()))
        v=[list(map(int,r.split())) for r in f]
    ns=len(K);ages=max(1,gap)+1;nc=cp+cd*ca
    assert ns==nb*ages*nh and len(v)==ages*nh
    assert all(len(row)==nc and min(row)>=0 and sum(row)>0 for row in K)
    assert all(not any(row[cp:]) for s,row in enumerate(K) if s//nh//nb<gap)
    to=[[(min(ages-1,a//nh+1)*nb+j*nb//cp if j<cp else (j-cp)//ca*nb//cd)*nh+a%nh for j in range(nc)] for a in range(ages*nh)]
    sums=list(map(sum,K));rew=[];P=[];rankfreq=[]
    mx1=mx2=mx3=-10**30
    for s,row in enumerate(K):
        aa=(s//nh//nb)*nh+(s//nh%nb)*nh//nb
        total=sums[s];dest=to[aa];p=[0]*ns;r=0;d1=d2=d3=freq=0
        for i,w in enumerate(row):
            if not w:continue
            r+=w*(lower_log(mass[i]*total,MS*w)-v[aa][i]*(L//Q)-H2)
            p[dest[i]]+=w
            if verbose:
                rank=1 if i<cp else 2
                u=F((i+1)**3,2*cp**3) if rank==1 else F((i-cp)//ca+1,3*cd)
                upu=-((-L*u.numerator)//u.denominator)
                sqrtu=isqrt((L*L*u.numerator)//u.denominator)+1
                logu=-lower_log(u.denominator,u.numerator)
                d1+=w*(3**rank)*upu;d2+=w*(2**rank)*sqrtu
                d3+=w*(rank*H2+logu+v[aa][i]*(L//Q))
                freq+=w*(rank-1)
        rew.append(r//total);P.append(p)
        rankfreq.append(L*freq//total)
        mx1=max(mx1,-(-d1//total));mx2=max(mx2,-(-d2//total));mx3=max(mx3,-(-d3//total))
    for rev in [False,True]:
        seen={0}
        while True:
            nxt=seen|{t for t in range(ns) if any((P[t][s] if rev else P[s][t])>0 for s in seen)}
            if nxt==seen:break
            seen=nxt
        assert len(seen)==ns
    assert any(P[s][s] for s in range(ns))
    f=[0.]*ns
    for _ in range(200):
        a=[rew[s]+sum(p*w for p,w in zip(P[s],f))/sums[s] for s in range(ns)]
        f=[x-a[-1] for x in a]
    fixed=list(map(round,f))
    r=min(rew[s]+sum(p*y for p,y in zip(P[s],fixed))//sums[s]-fixed[s] for s in range(ns))
    if verbose:
        print("max row E[3^rank u], E[2^rank sqrt(u)], and E[log(2^rank u) + parent coupon log cost] <=",mx1/L,mx2/L,mx3/L)
        g=[0.]*ns
        for _ in range(150):
            a=[rankfreq[s]+sum(p*y for p,y in zip(P[s],g))/sums[s] for s in range(ns)]
            g=[x-a[-1] for x in a]
        g=list(map(round,g))
        lo=min(rankfreq[s]+sum(p*y for p,y in zip(P[s],g))//sums[s]-g[s] for s in range(ns))
        hi=max(1+rankfreq[s]-(-sum(p*y for p,y in zip(P[s],g))//sums[s])-g[s] for s in range(ns))
        print("stationary dimer frequency in",lo/L,hi/L)
    return r


if __name__=="__main__":
    r=check(argv[1],argv[2],True)
    print("directed log surplus over root halves:",f"{r}/{L}")
    if r>0:print("certified static single-pivot pressure >=",f"{2*L+2*r}/{L}","> 2")
