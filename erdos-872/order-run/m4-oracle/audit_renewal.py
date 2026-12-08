from fractions import Fraction as F
from math import isqrt
from random import Random
import sys


def root(x,k):
    hi=1<<((x.bit_length()+k-1)//k)
    lo=0
    while lo<hi:
        m=(lo+hi+1)//2
        if m**k<=x:lo=m
        else:hi=m-1
    return lo


def integrals():
    B,S=4096,10**5
    total=0
    last=max(j for j in range(B+1) if j**13*50**4<=B**13*49**4)
    for j in range(2,last+1):
        a=j**13*S**4;b=B**13
        z=isqrt(isqrt(a//b))
        z += z**4*b < a
        A,D=40*S-29*z,80*(S+z)
        w=root((S**13*A**4)//D**4,13)
        assert (z-1)**4*b<a<=z**4*b
        assert w**13*D**4<=S**13*A**4<(w+1)**13*D**4
        total+=A*w
    bound=F(13*total,4*B*80*S*S)
    assert last==4070 and bound==F(13120901865992427,13107200000000000)>1
    return bound


def packet(m,C):
    b=F(m)
    while b>C:b/=2
    while 2*b<=C:b*=2
    return b


def parts(n,d):
    out=[(0,n)]
    for _ in range(d):
        out=[u for a,b in out for u in [(a,(a+b)//2),((a+b)//2,b)]]
    return out


def partitions():
    rng=Random(872);K=1/sum(F(1,a) for a in range(129,257))
    assert K<F(29,20)
    tested=0
    for _ in range(512):
        C=F(rng.randrange(2050,40000000),1000)
        A=sum(K/F(m+1)/packet(m,C) for m in range(128,256))
        assert A*C<=K
        for m in rng.sample(range(128,256),2):
            top=m*256;C1=min(C,F(top)-1)
            C2=max(F(2001,1000),C1*rng.randrange(24,99)/100)
            u,v=packet(m,C1),packet(m,C2)
            assert u>=v and (u/v).denominator==1
            d=(F(top)/v).numerator.bit_length()-1
            if d>9:continue
            coarse=parts(top,(F(top)/u).numerator.bit_length()-1);fine=parts(top,d)
            assert {a for a,b in coarse}<={a for a,b in fine}
            assert min(b-a for a,b in fine)>0 and max(b-a for a,b in fine)<=1+C2
            assert len(fine)*v==top;tested+=1
    return K,tested


def debt():
    rng=Random(8724);K=F(29,20);n=0
    for _ in range(500):
        s,w=[F(7)],[F(1),F(1,2)]
        for j in range(8):
            z=sum(si*wi for si,wi in zip(s,w))/(w[-1]*s[-1])
            t=F(rng.randrange(1,981),1000);sn=z*s[-1]/t;v=F(1,2)-K*t/4
            nxt=w[-1]/2-K/(4*sn)*sum(si*wi for si,wi in zip(s,w))
            assert w[-1]*v==nxt and sn/s[-1]>=F(100,49)
            s.append(sn);w.append(nxt)
            assert (1+t)/v==sum(si*wi for si,wi in zip(s,w))/(w[-1]*s[-1])
            n+=1
    return n


def hostile(path):
    sys.path.insert(0,path)
    import check_renewal as ref
    Base=ref.Board
    class Hostile(Base):
        def attack(self):
            self.stats["turns"]+=1
            j=self.stats["turns"]
            if j>18:return super().attack()
            candidates=[]
            for y in self.rng.sample(self.catalog,min(len(self.catalog),512)):
                if not self.legal(y):continue
                self.stats["legal_price_probes"]+=1
                dec=self.decode(y)
                if not dec:continue
                i=min(dec);low=dec[i]
                if len(low)>1:
                    ix=[self.bins[i].index(p) for p in low]
                    category=2 if len({0 if t<3 else 1 if t<7 else 2 for t in ix})>1 else 1
                else:category=0
                other=tuple(sorted(p for t,v in dec.items() if t!=i for p in v))
                value=max(sum(self.weights[t][-1] for t in self.ext[tuple(sorted((p,)+other))]) for p in low)
                candidates.append((category==j%3,value,y,category))
            if not candidates:return None
            _,_,y,category=max(candidates);self.played.append(y)
            self.stats["actual_S"]+=1
            self.stats[f"forced_class_{category}"]+=1
            return y
    ref.Board=Hostile
    n,stats=ref.arithmetic_replays(balanced=True)
    print("phase-adaptive integer stress:",n,stats)


if __name__=="__main__":
    b=integrals();k,n=partitions()
    print("exact sum",b,"excess",b-1,"packet bound",float(k),"nested pairs",n,"exact debt steps",debt())
    if len(sys.argv)>1:hostile(sys.argv[1])
