"""Construct exact split-star certificates by averaging virtual triads."""
from fractions import Fraction as F
from random import Random
from collections import Counter
from math import prod
import sys

# Tuple order w, V1, Vi, a1, ai. Return additions for E0,E1,Ei.
def virtual(h,a,b,x,y,z,p,q0,Q):
    assert y<=z and Q>=b*q0 and a*p+Q<a*x
    K=x-p; q=F(Q,b)
    if q>K:
        m=min(y,K)
        if y>=K: branch,j='3c.i',0
        elif z>=p: branch,j='3c.ii',p
        else: branch,j='3c.iii',z
        out=( (0,p,K,0,0), (y-m,0,m,y,0),
              (z-j,j,0,0,(Q+b*z+a*(p-j))//b-q0) )
        return branch,out
    t=q.numerator//q.denominator; f=q-t
    d=(h*K+Q)//(h+b); m=min(y,t); j=min(p,z)
    k=(f*b)//h if z>=p else 0
    out=( (0,p,d,0,0), (y-m,0,m,y,0),
          (z-j+k,j,0,0,(Q+b*z+a*(p-j))//b-q0) )
    if z<p: branch='q<=K,z<p,'+('y<=t' if y<=t else 'y>t')
    elif y<=t: branch='q<=K,z>=p,y<=t'
    else:
        ell=d-t;lam=F(y,y+p);g=F(z*ell,z+t+ell)
        delta=lam*q/(t+lam*g)-1
        branch='q<=K,delta<=0' if delta<=0 else 'q<=K,delta>0,ell='+str(ell)
        if delta>0 and ell==0: branch+=',f'+('>=1/2' if f>=F(1,2) else '<1/2')
        assert delta<=0 or x*delta<=z-p+k, (delta,h,a,b,x,y,z,p,q0,Q)
    return branch,out

SUPS=((1,2),(0,2,3),(0,1,4))

def verify_virtual(h,a,b,x,y,z,p,q0,Q):
    branch,out=virtual(h,a,b,x,y,z,p,q0,Q)
    weights=(h,h+a,h+b,a,b); counts=(x,y,z,p,q0)
    budget=sum(w*c for w,c in zip(weights,counts))+Q-b*q0
    rr=[]
    for E,n in zip(SUPS,out):
        assert all(isinstance(v,int) and v>=0 for v in n)
        assert all(n[i]==0 for i in range(5) if i not in E)
        assert sum(weights[i]*(counts[i]+n[i]) for i in E)<=budget, (h,a,b,x,y,z,p,q0,Q,out)
        rr.append(F(prod(counts[i] for i in E),prod(counts[i]+n[i] for i in E)))
    assert rr[0]+rr[1]+rr[2]*F(Q,b*q0)<=1, (branch,rr,h,a,b,x,y,z,p,q0,Q,out)
    return branch,tuple(rr)

def verify_star(h,aa,x,yy,pp):
    m=len(aa); R=sum(a*p for a,p in zip(aa,pp))
    j=min(range(m),key=lambda i:yy[i]);a=aa[j];y=yy[j];p=pp[j]
    if R>=a*x:
        r0=F(y,y+x);rr=[F(x,x+yj)*F(pj,yj+R//aj) for aj,yj,pj in zip(aa,yy,pp)]
        assert r0+sum(rr)<=1
        return 'large-private',r0+sum(rr)
    Q=R-a*p;r0=r1=F(1);rr=[];branches=set()
    for i in range(m):
        if i==j:continue
        branch,(u,v,w)=verify_virtual(h,a,aa[i],x,y,yy[i],p,pp[i],Q)
        branches.add(branch);r0=min(r0,u);r1=min(r1,v);rr.append(w)
    total=r0+r1+sum(rr)
    assert total<=1, (h,aa,x,yy,pp,total)
    return ','.join(sorted(branches)),total

def run_virtual(n):
    r=Random(872); seen=Counter();peak=F(0);tested=0
    for i in range(n):
        # Choose arbitrary virtual q rational >= q0, and force min-heavy hard case.
        x=r.choice([2,3,4,5,10,20,100,1000,1000000,r.randint(2,1000000)])
        p=r.randint(1,x-1) if i%3==0 else r.randint(1,min(20,x-1));K=x-p
        y=r.choice([1,2,3,5,10,100,1000,r.randint(1,100000)])
        z=y+r.choice([0,1,5,10,r.randint(1,10000)])
        b=F(r.randint(1,1000),r.randint(1,1000)); q0=r.randint(1,100)
        if i%3==0:q=F(q0)+F(r.randint(0,1000),r.randint(1,1000))
        elif i%3==1:q=F(q0)+F(r.randint(0,1000),1000)
        else:q=F(q0)+F(r.randint(0,100000),1000)
        Q=b*q;a=Q/K+F(r.randint(1,1000),r.randint(1,1000))
        h=b*F(r.randint(1,1000),r.randint(1,1000))*F(1,r.choice([1,10,100,1000,1000000]))
        branch,rr=verify_virtual(h,a,b,x,y,z,p,q0,Q)
        seen[branch]+=1;tested+=1;peak=max(peak,rr[0]+rr[1]+rr[2]*q/q0)
    print(tested,'virtual triads verified; maximum',peak)
    print('branches:',dict(sorted(seen.items())))

def run_star(n):
    r=Random(873);seen=Counter();peak=F(0)
    for i in range(n):
        m=r.randint(2,30);aa=[F(r.randint(1,1000),r.randint(1,1000)) for _ in range(m)]
        pp=[r.choice([1,2,3,10,100,1000,r.randint(1,1000)]) for _ in range(m)]
        yy=[r.choice([1,2,3,10,100,1000,r.randint(1,1000)]) for _ in range(m)]
        h=F(r.randint(1,1000),r.randint(1,1000));x=r.choice([1,2,3,10,100,1000,1000000,r.randint(1,100000)])
        branch,total=verify_star(h,aa,x,yy,pp);seen['large-private' if branch=='large-private' else 'virtual']+=1;peak=max(peak,total)
    print(n,'split-stars verified; maximum',peak)
    print('branches:',dict(sorted(seen.items())))

if __name__=='__main__':
    run_virtual(int(sys.argv[1]) if len(sys.argv)>1 else 10000)
    run_star(int(sys.argv[2]) if len(sys.argv)>2 else 10000)
