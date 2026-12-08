from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod
from random import Random
from triad_certificate import certificate,SUPPORTS


@cache
def optimize(v,C):
    if len(v)==1:return C//v[0]
    x,*t=v;t=tuple(t)
    return max(n*optimize(t,C-n*x) for n in range(1,(C-sum(t))//x+1))


def capcheck():
    tested=0
    for h,a,b in product(range(1,4),range(1,7),range(1,7)):
        v=(h,h+a,h+b,a,b)
        for k in product(range(1,4),repeat=5):
            C=sum(x*y for x,y in zip(v,k))
            _,g=certificate(h,a,b,*k)
            exact=F(0);bound=F(0)
            for e,inc in zip(SUPPORTS,g):
                n=[k[i]+inc[i] for i in e]
                optimum=optimize(tuple(sorted((v[i] for i in e),reverse=True)),C)
                assert all(x>=k[i] for x,i in zip(n,e))
                assert sum(x*v[i] for x,i in zip(n,e))<=C and prod(n)<=optimum
                m=prod(k[i] for i in e)
                exact+=F(m,optimum);bound+=F(m,prod(n))
            assert exact<=bound<=1
            tested+=1
    return tested


def lift():
    rng=Random(87261);branches=set()
    for _ in range(2500):
        h,a,b=[F(rng.randint(1,25),rng.randint(1,5)) for j in range(3)]
        weights=(h,a+h,b+h,a,b)
        portions=[];counts=[];mins=[];pos=[]
        for w in weights:
            parts=[rng.randrange(1,11) for i in range(rng.randrange(1,5))]
            portions.append([w*n/sum(parts) for n in parts])
            k=[rng.randrange(1,24) for _ in parts]
            counts.append(k);mins.append(min(k));pos.append(k.index(min(k)))
        C=sum(sum(x*y for x,y in zip(ww,kk)) for ww,kk in zip(portions,counts))
        branch,g=certificate(h,a,b,*mins);branches.add(branch);s=F(0)
        for E,inc in zip(SUPPORTS,g):
            cost=0;ratio=F(1)
            for i in E:
                u=counts[i][:]
                u[pos[i]]+=inc[i]
                cost+=sum(x*y for x,y in zip(u,portions[i]))
                ratio*=F(prod(counts[i]),prod(u))
            assert cost<=C; s+=ratio
        assert s<=1
    assert len(branches)==6


def classes():
    count=private=tied=0
    for r in range(2,13):
        common=1<<(2*r)
        heavy=(1<<r)-1
        Fm=[heavy]+[(heavy^(1<<j))|(1<<(j+r))|common for j in range(r)]
        strata={};allcost={}
        for f in Fm:
            e=f
            while e:
                w=(e&heavy).bit_count()+bool(e&common)
                idx=(e&heavy)|((e>>r)&heavy)
                strata.setdefault((idx,w,e.bit_count()),set()).add(e)
                allcost.setdefault((idx,w),set()).add(e)
                e=(e-1)&f
        for es in strata.values():
            count+=1
            if len(es)<2:continue
            for e in es:
                others=0
                for f in es-{e}:others|=f
                assert e&~others
            private+=1
        tied+=sum(len({e.bit_count() for e in es})>1 for es in allcost.values())
    return count,private,tied


if __name__=="__main__":
    print(capcheck(),"exhaustive exact integer donor reoptimizations")
    lift();print("2500 rational split-Venn certificates with independently scattered donor counts")
    print("cost/rank classes, nontrivial private strata, costs split by rank:",classes())
