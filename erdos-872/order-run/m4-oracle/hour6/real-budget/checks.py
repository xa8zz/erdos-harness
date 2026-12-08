from itertools import combinations, permutations
from math import prod
from sympy import Matrix, diag, ones, zeros, Rational as Q

def check(V,ets):
    n,d=V.shape
    weights=[Q(j+1,sum(range(1,len(ets)+1))) for j in range(len(ets))]
    x=Matrix([sum(w/len(e) for w,e in zip(weights,ets) if i in e) for i in range(n)])
    assert min(x)>0 and sum(x)==1 and V.T*x==zeros(d,1)
    X=diag(*x)
    C=(V.T*X*V).inv()
    H=V*C*V.T
    h=Matrix(H.diagonal()).T
    B=X-X*(ones(n)+H)*X
    drift=X*(d*ones(n,1)-h+V*C*V.T*X*h)
    normals=ones(n,1).row_join(V)
    assert normals.T*B==zeros(d+1,n) and normals.T*drift==zeros(d+1,1)
    assert B.rank()==n-1-d
    for e in ets:
        r=len(e)
        direct=sum(B[i,j]/(x[i]*x[j]) for i in e for j in e if i!=j)+sum(drift[i]/x[i] for i in e)
        assert direct==r*(1+d-r)
    return n,d,len(ets)

def project(V,t):
    U=Matrix([t]).nullspace()
    return V*Matrix.hstack(*U)

V=Matrix([[1,0,0],[1,1,0],[1,0,1],[0,1,0],[0,0,1]])
print("mixed unclamped operator:",check(project(V,[2,1,1]),[(1,2),(0,2,3),(0,1,4)]))
v=list(combinations(range(5),2))
V=Matrix([[int(j in e) for j in range(5)] for e in v])
H=[]
for perm in permutations(range(1,5)):
    if perm[0]>perm[-1]:continue
    path=(0,)+perm+(0,)
    H.append(tuple(v.index(tuple(sorted(t))) for t in zip(path,path[1:])))
assert all(V[list(e),:].rank()==5 for e in H)
assert all(any(i in e and j in e for e in H) for i,j in combinations(range(10),2))
print("pair-covered internally independent 5-cycles:",check(project(V,[2]*5),H))
