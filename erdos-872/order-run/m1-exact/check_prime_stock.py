from fractions import Fraction as F
from itertools import product
from check_stock_minimax import bellman,dot


C=[c for c in product(range(4),range(3),range(2)) if dot((4,5,7),c)<=12]
w=(3,7,5);x=(9,9,14)
p=(F(11,4),F(19,4),F(5,2));q=(F(9,4),F(14,3),F(23,8));t=(F(91,36),F(14,3),F(8,3))
for v in (p,q):
    assert dot(v,x)==F(205,2)
    for c in C:
        if max(c):assert dot(tuple(u-z for u,z in zip(w,v)),c)<=max(v[i] for i in range(3) if c[i])
assert max(dot(tuple(u-z for u,z in zip(w,t)),c) for c in C)==t[1]
assert dot(t,x)==F(1225,12) and dot(p,x)-dot(t,x)==F(5,12)
assert all(t[i]==(5*p[i]+4*q[i])/9 for i in (0,2))
S=bellman(C,w,(45,45,70))
vals=[S[9*n,9*n,14*n] for n in range(1,6)]
assert all(dot(t,x)*n-8<=v<=dot(t,x)*n for n,v in enumerate(vals,1))
print(len(C),"physical pickups; exact books and preprice; finite S values",vals)
