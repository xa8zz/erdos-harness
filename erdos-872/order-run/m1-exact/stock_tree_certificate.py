from fractions import Fraction as F
import json
from pathlib import Path
from sys import argv


def build():
    w=(10,17,4,11,9,8);d=len(w)
    maxs=[tuple(2*int(j==i) for j in range(d)) for i in range(d)]
    maxs.extend(tuple(int(j in t) for j in range(d)) for t in ((0,1,3),(0,2,4),(1,2,5),(3,4,5)))
    eq=[];ub=[];num=0
    def variable():
        nonlocal num
        k=num;num+=1;return k
    def subtree(I,m):
        if not I:return {}
        v={j:variable() for j in I};Ls=[];parts=[]
        projected={tuple(c[j] for j in I) for c in maxs}
        C=sorted(c for c in projected if not any(c!=a and all(x<=y for x,y in zip(c,a)) for a in projected))
        for i in I:
            L=variable();Ls.append(L)
            p=subtree(tuple(j for j in I if j!=i),L);p[i]=variable();parts.append(p)
            ub.append(({p[i]:1,L:-w[i]},0))
            for c in C:
                row={L:sum(w[j]*z for j,z in zip(I,c))}
                for j,z in zip(I,c):
                    if z or j==i:row[p[j]]=-z-int(j==i)
                ub.append((row,0))
        eq.append(({**{q:1 for q in Ls},m:-1},0))
        for j in I:eq.append(({**{p[j]:1 for p in parts},v[j]:-1},0))
        return v
    m=variable();eq.append(({m:1},1));root=subtree(tuple(range(d)),m)
    obj={z:1 for z in root.values()}
    return num,eq,ub,obj


def fit(cert):
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    from scipy.linalg import qr
    from flint import fmpz_mat,fmpq_mat
    import numpy as np
    num,eq,ub,obj=build()
    def matrix(rows):
        I=[];J=[];V=[]
        for i,(r,_) in enumerate(rows):
            for j,a in r.items():I.append(i);J.append(j);V.append(a)
        return coo_matrix((V,(I,J)),shape=(len(rows),num)).tocsr()
    z=np.zeros(num)
    for j,a in obj.items():z[j]=a
    t=linprog(z,A_ub=matrix(ub),b_ub=[v for _,v in ub],A_eq=matrix(eq),b_eq=[v for _,v in eq],bounds=(0,None))
    assert t.success,t.message
    d={"x":{str(j):str(F(float(v)).limit_denominator(10**7)) for j,v in enumerate(t.x) if abs(v)>1e-8},
       "e":{},"u":{}}
    data=[(key,j,rows[j][0],v) for key,row,rows in (("e",t.eqlin.marginals,eq),("u",t.ineqlin.marginals,ub))
          for j,v in enumerate(row) if abs(v)>1e-8]
    cols=[{} for _ in range(num)]
    for h,(_,_,r,_) in enumerate(data):
        for j,v in r.items():cols[j][h]=v
    tight=[j for j,r in enumerate(cols) if r and abs(sum(data[h][3]*v for h,v in r.items())-obj.get(j,0))<1e-7]
    A=np.zeros((len(tight),len(data)),dtype=np.int32)
    for z,j in enumerate(tight):
        for h,v in cols[j].items():A[z,h]=v
    _,r,piv=qr(A.T.astype(float),mode="economic",pivoting=True)
    rank=int(np.sum(np.abs(np.diag(r))>1e-8));sel=list(map(int,piv[:rank]))
    _,r,piv=qr(A[sel].astype(float),mode="economic",pivoting=True)
    selected=list(map(int,piv[:rank]));free=sorted(set(range(len(data)))-set(selected))
    vals=[F(float(v)).limit_denominator(10**9) for _,_,_,v in data]
    R=[F(obj.get(tight[j],0))-sum(vals[k]*int(A[j,k]) for k in free) for j in sel]
    B=fmpq_mat([[str(z)] for z in R]);mat=fmpz_mat(A[np.ix_(sel,selected)].tolist())
    sol=fmpq_mat(mat).solve(B)
    for h,k in enumerate(selected):vals[k]=F(str(sol[h,0]))
    for (key,j,_,_),v in zip(data,vals):
        if v:d[key][str(j)]=str(v)
    cert.write_text(json.dumps(d,sort_keys=True,separators=(",",":"))+"\n")


def verify(cert):
    n,eq,ub,obj=build();raw=json.loads(cert.read_text())
    def arr(key,length):
        z=[F(0)]*length
        for j,v in raw[key].items():z[int(j)]=F(v)
        return z
    x=arr("x",n);e=arr("e",len(eq));u=arr("u",len(ub));assert min(x)>=0 and max(u)<=0
    def dot(r,x):return sum(a*x[j] for j,a in r.items())
    assert all(dot(r,x)==b for r,b in eq) and all(dot(r,x)<=b for r,b in ub)
    dual=[F(0)]*n
    for (r,_),v in zip(eq+ub,e+u):
        if v:
            for j,a in r.items():dual[j]+=a*v
    assert all(v<=obj.get(j,0) for j,v in enumerate(dual))
    gain=dot(obj,x);assert gain==sum(v*b for (_,b),v in zip(eq+ub,e+u))
    print(n,"variables,",len(eq),"equalities,",len(ub),"inequalities; exact primal = dual =",gain,
          "vs phased 449/11; cert sparse entries",sum(map(len,raw.values())))


if __name__=="__main__":
    p=Path(__file__).with_name("six-stock-tree.json")
    if len(argv)>1:fit(p)
    verify(p)
