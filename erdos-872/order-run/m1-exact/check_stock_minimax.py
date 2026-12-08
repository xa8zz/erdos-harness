from fractions import Fraction as F
from itertools import combinations,product


def menu(rows):
    return sorted(set().union(*(set(product(*(range(t+1) for t in c))) for c in rows)))


def dot(x,y):return sum(a*b for a,b in zip(x,y))


def bellman(C,w,bound):
    d=len(w);S={};P={}
    for x in product(*(range(v+1) for v in bound)):
        if not any(x):S[x]=P[x]=0;continue
        q=list(x);v=[]
        for i in range(d):
            if q[i]:
                q[i]-=1;v.append(P[tuple(q)]);q[i]+=1
        S[x]=min(v)
        P[x]=max(dot(w,c)+S[tuple(a-b for a,b in zip(x,c))] for c in C if all(b<=a for a,b in zip(x,c)))
    return S


def vertices(C,w):
    out=set()
    for high in (0,1):
        H=[(1,0,0),(-1,0,-w[0]),(0,1,0),(0,-1,-w[1]),((1,-1) if high==0 else (-1,1))+(0,)]
        for c in C:
            if c==(0,0):continue
            k=high if c[high] else 1-high
            H.append((c[0]+int(k==0),c[1]+int(k==1),dot(c,w)))
        for (a,b,u),(d,e,v) in combinations(H,2):
            det=a*e-b*d
            if not det:continue
            p=F(u*e-b*v,det),F(a*v-u*d,det)
            if all(x*p[0]+y*p[1]>=z for x,y,z in H):out.add(p)
    assert out;return out


def run():
    count=0;margins=0
    for M,w in [([(2,0),(0,3),(1,1)],(2,5)), ([(3,1),(1,2)],(3,2)), ([(1,1)],(1,1))]:
        C=menu(M);A=vertices(C,w);S=bellman(C,w,(36,36));B=max(map(sum,C))
        for x,v in S.items():
            u=min(dot(p,x) for p in A);assert v<=u;count+=1
        for p,q in product(A,A):
            for j in range(5):
                g=tuple((j*a+(4-j)*b)/4 for a,b in zip(p,q))
                h=max(dot(tuple(a-b for a,b in zip(w,g)),c) for c in C);i=max(range(2),key=lambda k:g[k]);D=g[i]-h
                if D<=0:continue
                v=list(g);v[i]-=D/(B+1)
                assert all(dot(tuple(a-b for a,b in zip(w,v)),c)<=max(v[i] for i,z in enumerate(c) if z) for c in C if max(c))
                margins+=1
    C=menu([(1,1,0),(1,0,1),(0,1,1)]);w=(4,1,1);S=bellman(C,w,(20,40,40))
    p=(F(9,4),F(5,8),F(5,8));assert max(dot(tuple(a-b for a,b in zip(w,p)),c) for c in C)==F(17,8)
    for n in range(1,21):assert F(75*n,16)-5<=S[n,2*n,2*n]<=F(75*n,16)<F(19*n,4)
    print(count,"two-type Bellman upper checks;",margins,"two-price corrections; 20 three-type adaptive bounds")


if __name__=="__main__":run()
