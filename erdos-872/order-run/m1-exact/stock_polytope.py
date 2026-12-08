from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def solve(rows):
    d=len(rows);a=[list(map(F,r)) for r in rows]
    for j in range(d):
        k=next((k for k in range(j,d) if a[k][j]),None)
        if k is None:return
        a[k],a[j]=a[j],a[k];q=a[j][j];a[j]=[z/q for z in a[j]]
        for k in range(d):
            if k==j or not a[k][j]:continue
            q=a[k][j];a[k]=[s-q*t for s,t in zip(a[k],a[j])]
    return tuple(s[-1] for s in a)


def vertices(ineq,d):
    rows=list(set(ineq));ans=set()
    for active in combinations(rows,d):
        x=solve(active)
        if x is not None and all(dot(h[:-1],x)>=h[-1] for h in rows):ans.add(x)
    return ans


def essential(vertices):
    return sorted(p for p in vertices if not any(q!=p and all(a<=b for a,b in zip(q,p)) for q in vertices))


def face_facets(prices):
    d=len(prices[0])
    if not d:return []
    e=[tuple(int(i==j) for j in range(d))+(0,) for i in range(d)];ones=(1,)*d+(1,)
    tests=set()
    for p in prices:
        walls=e+[tuple(a-b for a,b in zip(q,p))+(0,) for q in prices if q!=p]
        for active in combinations(walls,d-1):
            x=solve((*active,ones))
            if x and min(x)>=0 and all(dot(x,q)>=dot(x,p) for q in prices):tests.add((*x,dot(p,x)))
    return sorted(tests)


def books(C,w):
    w=tuple(map(F,w));d=len(w)
    C=list(map(tuple,C));b0=tuple(0 for _ in w)
    assert b0 in C and all(all(z>=0 and z==int(z) for z in c) and len(c)==d for c in C)
    assert all(c[:j]+(x-1,)+c[j+1:] in C for c in C for j,x in enumerate(c) if x)
    assert all(b0[:j]+(1,)+b0[j+1:] in C for j in range(d))

    @lru_cache(None)
    def recurse(I):
        if not I:return [()]
        d=len(I);ww=tuple(w[i] for i in I)
        menu={tuple(c[i] for i in I) for c in C}
        maximal=[c for c in menu if not any(c!=a and all(z<=r for z,r in zip(c,a)) for a in menu)]
        base=[]
        for j in range(d):
            e=tuple(int(k==j) for k in range(d))
            base.extend([(*e,0),(*(-z for z in e),-ww[j])])
        allverts=set()
        for j in range(d):
            rows=base.copy()
            for c in maximal:rows.append((*(z+int(k==j) for k,z in enumerate(c)),dot(ww,c)))
            for a in face_facets(recurse(I[:j]+I[j+1:])):
                rows.append(a[:j]+(0,)+a[j:])
            allverts.update(vertices(rows,d))
        return essential(allverts)
    return recurse(tuple(range(d)))


def fractional_reply(C,w,E,y,i):
    actions=sorted(c for c in C if not any(c!=a and all(z<=r for z,r in zip(c,a)) for a in C))
    assert all(y[j]>=max(c[j] for c in C)+1 for j in range(len(y)))
    u=min(dot(p,y) for p in E);d=len(actions)-1
    if d==0:
        q=actions[0]
        assert all(dot(w,q)+dot(p,[a-b-int(j==i) for j,(a,b) in enumerate(zip(y,q))])>=u for p in E)
        return actions,[F(1)]
    H=[tuple(int(k==j) for k in range(d))+(0,) for j in range(d)]
    H.append((-1,)*d+(-1,))
    for p in E:
        gains=[dot(tuple(a-b for a,b in zip(w,p)),c) for c in actions]
        H.append(tuple(z-gains[-1] for z in gains[:-1])+(u-dot(p,y)+p[i]-gains[-1],))
    for active in combinations(H,d):
        z=solve(active)
        if z is not None and all(dot(z,h[:-1])>=h[-1] for h in H):
            return actions,[*z,1-sum(z)]
    raise AssertionError((w,y,i))
