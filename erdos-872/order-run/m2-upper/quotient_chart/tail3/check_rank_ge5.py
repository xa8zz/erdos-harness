from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
from random import Random
from math import prod
from subprocess import run

P=Path(__file__).resolve().parent
D=1<<30
S=10**55

def apply(v,w):
    d=w.denominator+w.numerator
    return (v*w.denominator+d-1)//d

def offer(s):
    slack=1-sum(s)
    rest=sorted(x for x in s if x<=slack)
    k=len(rest)
    if not k:
        return F(1)
    if k==1 or rest[0]+rest[1]>slack:
        return F(1,1+slack//rest[0])
    return (k/(slack+sum(rest)))**k*prod(rest)

def roots(r,g):
    x,v=F(g.randrange(1,24),24),F(g.randrange(25),24)
    s=x/(3+v)
    f=[(1-(1-v)*s)/2,(1-(1+v)*s)/2]
    for _ in range(2,r):
        lower=f[0]/(1+f[0])
        a=lower+(F(1,2)-lower)*F(g.randrange(17),16)
        f=[a,*[(1-a)*t for t in f]]
    return f

def enclosure(x,g,j=10000):
    z=x*D
    return [max(0,int(z)-g.randrange(j)),min(D,-int(-z)+1+g.randrange(j))]

def measure(f,k,K,child_lock):
    r=len(f)
    n=len(k)
    atoms=f+k
    v=S
    m=len(atoms) if child_lock else max(K,n)
    for i in range(1,min(len(atoms),m)+1):
        for ids in combinations(range(len(atoms)),i):
            if all(j in ids for j in range(r)):continue
            s=[atoms[j] for j in ids]
            g=offer(s) if all(j<r+int(child_lock) for j in ids) or i<=K else F()
            v=apply(v,g)
    return F(v,S)

def main():
    g=Random(20261208)
    chart_in=[];chart_true=[]
    cont_in=[];cont_true=[]
    for r in range(5,11):
        for j in range(12):
            f=roots(r,g)
            u=1-sum(f)
            child=sorted([g.randrange(1,15) for _ in range(1+j%4)],reverse=True)
            child=[F(t,sum(child)) for t in child]
            high=len(child)>=2 and child[1]<=(1-child[0])/2
            if r<=7:
                cc=[r,r,3,*[z for a in f+[u,child[0]] for z in enclosure(a,g)],int(high),
                    *[enclosure(1-sum(f[:j+1]),g)[1] for j in range(r)]]
                chart_in.append(' '.join(map(str,cc)))
                chart_true.append(measure(f,[a*u for a in child],r,True))
            if r>=7:
                d=2+j%4;K=min(7,r-1)
                rr=1-sum(f[:d])
                xn=f[d-1]/(1-sum(f[:d-1]))
                hull=[enclosure(a,g) for a in f[:d]+[xn,rr]]
                cc=[d,r,K,*[z for h in hull for z in h]]
                cont_in.append(' '.join(map(str,cc)))
                atoms=f+[a*u for a in child]
                v=S
                for k in range(1,max(d,K)+1):
                    for idx in combinations(range(len(atoms)),k):
                        s=[atoms[i] for i in idx]
                        w=offer(s) if idx[-1]<d else k**k*prod(s) if k<=K else F()
                        if idx[-1]>=d and k<=K:
                            hs=[i for i in idx if i<d]
                            slack=min(D-sum(hull[i][0] for i in hs),
                                      hull[-1][1]+sum(hull[i][1] for i in range(d) if i not in hs))
                            locked=[i for i in hs if hull[i][0]>slack]
                            cap=F(1)-sum(atoms[i] for i in locked)
                            rest=[atoms[i] for i in idx if i not in locked]
                            w=max(w,prod(rest)*(len(rest)/cap)**len(rest))
                        v=apply(v,w)
                cont_true.append(F(v,S))
    for proc,inp,truth,Q in [
        ([P/'rank56','--probe-prefix'],chart_in,chart_true,10**16),
        ([P/'continuation','probe'],cont_in,cont_true,10**12),
    ]:
        values=run(proc,input='\n'.join(inp),capture_output=True,text=True,check=True).stdout.split()
        assert len(values)==len(truth)
        assert all(F(int(v),Q)>=p for v,p in zip(values,truth))
        print(proc[-1],len(truth),'exact rational price checks passed')

if __name__=='__main__':
    main()
