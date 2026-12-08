from itertools import product
from check_stock_minimax import dot,menu


def bell(A,C,w,b):
    S={};P={}
    for x in product(*(range(v+1) for v in b)):
        if not max(x):S[x]=P[x]=0;continue
        def moves(M):
            for c in M:
                y=tuple(a-t for a,t in zip(x,c))
                if max(c) and min(y)>=0:yield c,y
        S[x]=min(P[y] for _,y in moves(A));P[x]=max(dot(w,c)+S[y] for c,y in moves(C))
    return S,P


count=0
for m,n,w,b in [([(1,1)],[(1,0),(0,1)],(1,1),(36,36)),
    ([(1,2),(2,0)],[(3,1),(0,2)],(5,3),(24,21)),
    ([(1,1,0),(0,1,1)],[(1,0,1),(0,2,1)],(2,6,3),(8,9,11))]:
    A,C=map(menu,(m,n));S,P=bell(A,C,w,b);s,p=bell(C,A,w,b)
    for x in S:
        assert S[x]+p[x]==P[x]+s[x]==dot(w,x)
        assert 0<=P[x]-S[x]<=max(dot(w,c) for c in C);count+=1
    if w==(1,1):assert all(S[j,j]==3*j//4 for j in range(35))
print(count,"exact two-menu complement and initiative checks; nonconcave diagonal 3/4")
