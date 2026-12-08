from fractions import Fraction as Q
from random import Random
from itertools import combinations
import csv
import sys


def floor_root(n,e):
    if n<2:return n
    x=1<<((n.bit_length()+e-1)//e)
    while True:
        y=((e-1)*x+n//(x**(e-1)))//e
        if y>=x:return x
        x=y


def phases():
    M,S,N=2048,10**5,128
    end=floor_root(M**35*6**11//5**11,35)
    ts=[]
    for j in range(2,end+1):
        target=Q(j,M)**35*S**11
        f=floor_root(target.numerator//target.denominator,11)
        z=f+int(f**11<target)
        assert (z-1)**11<target<=z**11
        ts.append(Q(z,S))
    assert end==2168
    rows=[]
    phi=lambda u:1+7*u/50
    for i in range(N//2):
        u=Q(i,N);total=0
        for t in ts:
            v=Q(1,2)-13*t/(32*(1+t*u))
            unew=v*(1+t*u)/(1+t)
            base=v/(1+t)
            per=base**11*S**35
            w=floor_root(per.numerator//per.denominator,35)
            assert w**35<=per<(w+1)**35
            y=v*w*phi(unew)
            total+=y.numerator//y.denominator
        lb=Q(35*total,11*M*S)/phi(Q(i+1,N))
        assert lb>1
        rows.append(lb)
    assert min(rows)==Q(482390727,482099200)
    return rows


def guards():
    rng=Random(87224);cases=0
    for _ in range(3000):
        w=[rng.randint(0,200) for i in range(rng.randint(1,14))]
        V=set(range(len(w)));edges=set(combinations(V,2))
        for complete in [False,True]:
            E=edges.copy() if complete else {(i,i+1) for i in range(0,len(w)-1,2)}
            banned={e for e in E if rng.random()<.28}
            def potential(V,B):
                if complete:
                    return Q(2*sum(w[i] for i in V)-sum(min(w[i],w[j]) for i,j in B if i in V and j in V),3)
                return Q(sum(w[i] for i in V),2)+Q(sum(min(w[i],w[j]) for i,j in E-B if i in V and j in V),4)
            legal=E-banned
            if complete:
                i=max(V,key=w.__getitem__);z=[j for j in V if tuple(sorted([i,j])) in legal]
                take={i,max(z,key=w.__getitem__)} if z else {i}
            else:
                components=[set(e) for e in legal]+[{j}for j in V if all(j not in e for e in legal)]
                take=max(components,key=lambda b:sum(w[i] for i in b)-potential(b,set()))
            rem=V-take
            successors=[(rem,banned)]+[(rem-{j},banned)for j in rem]+[(rem,banned|{e})for e in legal if set(e)<=rem]
            for left,B in successors:
                assert sum(w[i]for i in take)+potential(left,B)>=potential(V,banned)
                cases+=1
    return cases


def old_upper():
    M,S=256,10**4;tot=0
    for j in range(M):
        low=Q(j,M)**35*S**11
        z=floor_root(low.numerator//low.denominator,11)
        t=Q(z,S);v=Q(1,2)-Q(9,25)*t
        r=(v/(1+t))**11*S**35
        ceil=floor_root(r.numerator//r.denominator,35)+1
        tot+=v*Q(ceil,S)
    upper=tot*Q(35,11*M)
    assert upper==Q(1372301794003,1408000000000)<1
    return upper


if __name__=="__main__":
    rows=phases()
    if len(sys.argv)>1:
        with open(sys.argv[1],"w") as f:
            w=csv.writer(f,lineterminator="\n");w.writerow(["i","u_lo","u_hi","exact_lower"])
            for i,r in enumerate(rows):w.writerow([i,Q(i,128),Q(i+1,128),r])
    print(len(rows),"rows, min",min(rows),"at",rows.index(min(rows)),"guard replies:",guards(),"old upper",old_upper())
