from fractions import Fraction as F
from sys import argv

from dimer_sign_row import L, MS, Q, lower_log


def upper_slope(policy,cells,native_prime=0):
    with open(policy) as p:
        hdr=list(map(int,p.readline().split()))
        K=[list(map(int,r.split())) for r in p]
    nb,g,cp,cd,ca,nh,ct,cs,cb,c4,k4=hdr
    b=cp+cd*ca;b4=b+ct*cs*cb;nc=b4+c4*k4;ns=len(K)
    mass=[0]*nc;lg=[0]*nc;u0=10**64
    prime_i=0
    den=2*native_prime**3
    with open(cells) as f:
        next(f)
        for st in f:
            z=st.split();j=int(z[0]);ul=int(z[1]);m=int(z[-1]);mass[j]+=m
            if native_prime and j<cp:
                i=prime_i;prime_i+=1
                assert j==i*cp//native_prime and ul==Q*i**3//den
                assert int(z[2])==-(-Q*(i+1)**3//den)
                w=-lower_log(i**3,den) if i else -lower_log(1,den)-(-500*L//199)
            else:w=-lower_log(ul,Q) if ul else -lower_log(1,u0)
            lg[j]+=m*w
    assert prime_i==native_prime
    sums=list(map(sum,K))
    amp=max(F(MS*w,sums[s]*mass[j]) for s,row in enumerate(K) for j,w in enumerate(row))
    assert F(1,4)+F(602,1000)<1
    extra=amp*F(4,10**16)*F(sum(2**(r*r) for r in range(1,5)),1-F(1,4)-F(602,1000))
    e=-(-L*extra.numerator//extra.denominator)
    rew=[];P=[]
    for s,row in enumerate(K):
        xx=sum(w*(-(-lg[j]//mass[j])) for j,w in enumerate(row))
        rew.append(-(-xx//sums[s])+e);p=[0]*ns
        age=s//nh//nb;ib=s//nh%nb
        for j,w in enumerate(row):
            n=(min(max(1,g),age+1)*nb+j*nb//cp if j<cp else (j-cp)//ca*nb//cd if j<b else
               (j-b)//(cs*cb)*nb//ct if j<b4 else (j-b4)//k4*nb//c4)*nh+ib*nh//nb
            p[n]+=w
        P.append(p)
    h=[0.]*ns
    for _ in range(150):
        z=[rew[s]+sum(w*x for w,x in zip(P[s],h))/sums[s] for s in range(ns)]
        h=[x-z[-1] for x in z]
    h=list(map(round,h))
    top=max(rew[s]-(-sum(w*x for w,x in zip(P[s],h))//sums[s])-h[s] for s in range(ns))
    return top


if __name__=="__main__":
    z=upper_slope(argv[1],argv[2]);print("stationary E[-log u] <=",f"{z}/{L}")
    if len(argv)>3:
        r=int(argv[3]);print("positive witnessed exponents above",F(602,1000)-F(r,z))
