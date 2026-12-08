from fractions import Fraction as F
from itertools import combinations
from math import floor, log
from random import Random


def signed(seed):
    g=Random(seed)
    k=2+seed%4
    ns=2*(k+1)
    nr=6
    # Under complete-bin exchange, gross may depend on lower type but not label.
    m=g.randrange(1,6)
    w=[g.randrange(1,12) for _ in range(m)]
    fs=[g.randrange(4) for _ in range(m)]
    fr=[g.randrange(5) for _ in range(m)]
    T={(s,r,j) for s in range(ns) for r in range(nr) for j in range(m)}
    cap=set(range(ns))
    for i in range(0,ns,k+1):cap.remove(g.randrange(i,i+k+1))
    high_banned={t for t in T if g.random()<.09}
    if seed%3==0:
        ghost=g.randrange(ns)
        high_banned.update(t for t in T if t[0]==ghost)
    old={t:g.randrange(10) if g.random()<.4 else 0 for t in T}
    ds={t:0 for t in T}
    dr={t:0 for t in T}
    for s in cap:
        row=[t for t in T if t[0]==s]
        budget=sum(fs[t[2]] for t in row)
        for _ in range(budget):ds[g.choice(row)]+=1
    raw_rows={r:sum(w[j]-old[s,r,j]-ds[s,r,j] for s,rr,j in T if s in cap and r==rr and (s,r,j) not in high_banned) for r in range(nr)}
    by=sorted(range(nr),key=lambda r:-max(0,raw_rows[r]))
    selected={g.choice(by[i:i+2]) for i in range(0,nr,2)}
    selected={r for r in selected if raw_rows[r]>0}
    for r in selected:
        row=[t for t in T if t[0] in cap and t[1]==r]
        budget=sum(fr[t[2]] for t in row)
        for _ in range(budget):dr[g.choice(row)]+=1
    child=lambda s,r: max(0,sum(w[j]-old[s,r,j]-ds[s,r,j]-dr[s,r,j] for j in range(m) if (s,r,j) not in high_banned))
    attained=F(sum(child(s,r) for s in cap for r in selected),2)
    chi=F(k,k+1)
    tel=F(max(max(0,v) for v in raw_rows.values()),4)
    prop=(chi*sum(w[j] for _,_,j in T)-sum(w[t[2]] for t in high_banned)-sum(old.values())-chi*sum(fs[j] for _,_,j in T)-chi*sum(fr[j] for _,_,j in T))/4 - tel
    assert attained>=prop
    assert sum(ds.values())<=chi*sum(fs[j] for _,_,j in T)
    assert sum(dr.values())<=chi/2*sum(fr[j] for _,_,j in T)
    return sum(v<0 for v in raw_rows.values()),bool(selected)


def geometry():
    tests=0
    mine_s=mine_r=1
    for a in [F(i,1000) for i in range(1,200)]:
        lo=F(1005,1000)*(1+2*a);hi=F(4995,1000)-a
        for t in [lo+(hi-lo)*j/8 for j in range(9)]:
            X=1+t+a
            assert a/X<F(1661,10000) and 1/X>F(1667,10000) and (1+a)/X<F(499,1000)
            assert t/X>F(501,1000) and (t+a)/X<F(83325,100000) and (1+t)/X>F(90,100)
            s_slack=t-X/F(2008,1000)-a/2
            r_slack=1-(1+a)/F(134,100)-a/2
            mine_r=min(mine_r,r_slack);mine_s=min(mine_s,s_slack)
            assert min(r_slack,s_slack)>F(5,1000)
            for frac in (F(1,3),F(3,4),F(1)):
                budget=a*frac
                for q in (F(201,100),F(350,100),F(599,100)):
                    ap=budget/q
                    k=floor(budget/ap-F(5,1000))
                    for add,pitch in ((t,X/F(2008,1000)),(1,(1+a)/F(134,100))):
                        old=floor((budget+add)/ap);D=1+floor(pitch/ap)
                        assert old-D+1>=k+1
                        # A full width k+1 also covers any placement of ghost holes.
                        for residue in (0,D//3,2*D//3,D-1):
                            assert residue+k+1<=old
                        tests+=1
    return tests,mine_s,mine_r


def opening():
    p,s,r=2,43,199
    n=p*s*r
    prop={j for j in range(2,n+1)}
    D=set();U=set()
    for who,x in [('P',2**14),('S',10007),('P',r*47),('S',p*r)]:
        assert x in prop-D-U
        if who=='S':
            assert all(x%h or h in D for h in range(2,x))
            U.update(range(x,n+1,x))
        else:
            assert all(h in U for h in range(2*x,n+1,x))
            D.update(h for h in range(2,x+1) if x%h==0)
    a=log(p)/log(s);R=log(r)/log(s)
    assert a<.199 and R>=1.005*(1+2*a) and R+a<=4.995
    assert r in D and n in U
    return n,p*r


if __name__=='__main__':
    print('real r-only opening',opening(),flush=True)
    print('exact cover cases, margin s/r',geometry(),flush=True)
    z=[signed(i) for i in range(2200)]
    print('signed schedules, negative r rows, nonempty last pool',len(z),sum(a for a,_ in z),sum(b for _,b in z))
