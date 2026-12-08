from functools import cache
from math import isqrt


def radical(n):
    u=n;r=1
    for p in range(2,isqrt(n)+1):
        if not u%p:
            r*=p
            while not u%p:u//=p
    return r*u


def values(xs,weights):
    d=[sum(1<<j for j,y in enumerate(xs) if not x%y) for x in xs]
    u=[sum(1<<j for j,y in enumerate(xs) if not y%x) for x in xs]
    @cache
    def solve(m):
        if not m:return 0,0
        lo=[];hi=[]
        for i in range(len(xs)):
            b=1<<i
            if b&m and m&d[i]==b:
                lo.append(solve(m&~u[i])[0])
            if b&m and m&u[i]==b:
                pts=sum(weights[j] for j in range(len(xs)) if (m&d[i])>>j&1)
                hi.append(pts+solve(m&~d[i])[1])
        return max(hi),min(lo)
    result=solve((1<<len(xs))-1)
    return result,solve.cache_info().currsize


def audit():
    comparisons=states=0
    for n in range(2,24):
        for root in (0,1):
            for removed in ((),(2,),(3,5)):
                xs=[x for x in range(2-root,n+1) if all(x%p for p in removed)]
                sf=[x for x in xs if x==radical(x)]
                for mode in range(3):
                    w=lambda x:(1 if mode==0 else int(x>n//2) if mode==1 else ((x*109+n*7)%11))
                    a,ak=values(xs,[w(x) if x in sf else 0 for x in xs])
                    b,bk=values(sf,[w(x) for x in sf]);assert a==b,(n,root,removed,mode,a,b)
                    comparisons+=2;states+=ak+bk
    N=200000
    rad=[1]*(N+1)
    for p in range(2,N+1):
        if rad[p]!=1:continue
        for k in range(p,N+1,p):rad[k]*=p
    assert all(rad[x]==radical(x) for x in range(1,3500))
    B=36
    counts=[0]*(N+1);checked=0
    for x in range(1,N+1):
        if x//rad[x]<=B:counts[rad[x]]+=1
    for y in range(1,N+1):
        if y!=rad[y]:continue
        model=sum(y%rad[d]==0 and d*y<=N for d in range(1,B+1))
        assert counts[y]==model;checked+=1
    print("weighted start comparisons",comparisons,"independent DP states",states,"exact radical fiber counts",checked)


if __name__=="__main__":audit()
