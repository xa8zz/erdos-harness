from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod

def potential(edges, p, s):
    return sum((F(1, 2**len(e-p-s)) for e in edges if not e&s), F())

def marginal(edges,p,s,v):
    return potential(edges,p|{v},s)-potential(edges,p,s)

def anchored_check():
    V=set(range(6))
    strata=[frozenset((0,1,2)),frozenset((3,4,5))]
    primary=[(F(1,3),)*3+(F(2,3),)*3,
             (F(1,2),)*3+(F(1,5),)*3]
    edges=[list(map(frozenset,[(0,3),(1,4),(2,5),(0,4,5),(0,3)])),
           list(map(frozenset,[(0,1,3),(1,2,4),(0,5),(2,4),(0,5)]))]
    count=0
    for ownership in product(range(3),repeat=len(V)):
        p={v for v in V if ownership[v]==1}
        s={v for v in V if ownership[v]==2}
        U=V-p-s
        if not U:continue
        a=[[marginal(e,p,s,v) if v in U else F() for v in V] for e in edges]
        for prices in ((1,1,1,1),(2,5,7,3),(0,1,3,7)):
            score=lambda v: sum(prices[j]*primary[j][v] for j in range(2))+sum(prices[2+t]*a[t][v] for t in range(2))
            high=max(score(v) for v in U)
            for u in U:
                if score(u)!=high:continue
                R=next(z for z in strata if u in z)
                for second in (R&U)-{u}:
                    X={u,second}
                    for v in (U-X)|{None}:
                        sv=0 if v is None else score(v)
                        assert sv<=score(u)
                        for j in range(2):
                            assert sum(primary[j][x] for x in X)/2==primary[j][u]
                        for t,e in enumerate(edges):
                            gain=potential(e,p|X,s)-potential(e,p,s)
                            assert gain>=a[t][u]
                            if v is not None:
                                loss=potential(e,p|X,s)-potential(e,p|X,s|{v})
                                cd=sum(sum(v in z and x in z for z in e) for x in X)
                                assert loss<=a[t][v]+cd
                        count+=1
    print("exact anchored marginal pair comparisons:",count)

def retirement_check():
    n=5
    edges=[(1<<a)|(1<<b) for a,b in combinations(range(n),2)]
    count=0
    for emask in range(1<<len(edges)):
        boxes=[e for j,e in enumerate(edges) if emask>>j&1]
        @cache
        def walk(live,failed):
            nonlocal count
            count+=1
            assert not any(e&failed==e for e in boxes)
            if not live:return
            for v in range(n):
                if live>>v&1:
                    k=1<<v
                    walk(live^k,failed)
                    if not any(e&k and e&live==e for e in boxes):
                        walk(live^k,failed|k)
        walk((1<<n)-1,0)
    print("static box retirement states:",count)

@cache
def high_guard_value(a,b,ready,z,p):
    if sum(a)+b==0:return 0
    moves=[]
    for i,x in enumerate(a):
        for k in range(1,min(2 if p else 1,x)+1):
            q=list(a); q[i]-=k
            moves.append((k if p else 0)+high_guard_value(tuple(sorted(q)),b,ready,z,not p))
    for k in range(1,min(2 if p else 1,b)+1):
        moves.append((20*k if p else 0)+high_guard_value(a,b-k,ready or p,z,not p))
    if p and ready and prod(a)>z:
        moves.append(3+high_guard_value(tuple(x-1 for x in a),b,ready,z,False))
    if not p:
        moves.append(high_guard_value(a,b,ready,z+1,True))
    return (max if p else min)(moves)

def colored_value(m,w,first):
    @cache
    def value(a,p):
        if not sum(a):return 0
        moves=[]
        for i,x in enumerate(a):
            for k in range(1,min(2 if p else 1,x)+1):
                q=list(a);q[i]-=k
                moves.append((k*w[i] if p else 0)+value(tuple(q),not p))
        if p:
            for k in (2,3):
                for S in combinations(range(3),k):
                    if all(a[i] for i in S):
                        q=list(a)
                        for i in S:q[i]-=1
                        moves.append(sum(w[i] for i in S)+value(tuple(q),False))
        return (max if p else min)(moves)
    return value((m,)*3,first)

if __name__=="__main__":
    anchored_check()
    retirement_check()
    result=[high_guard_value((6,6,6),6,False,0,p) for p in (False,True)]
    assert result==[93,93]
    print("high-guard full weighted minimax, S/P:",result,"baseline",92)
    result=[colored_value(6,(4,2,1),p) for p in (False,True)]
    assert result==[28,29]
    print("geometric full weighted minimax, S/P:",result,"baseline",28)
    result=[colored_value(6,(1,1,1),p) for p in (False,True)]
    assert result==[13,13]
    print("clipped game (different objective), S/P:",result,"baseline",12)
