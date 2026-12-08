from fractions import Fraction as F
from itertools import product
w=(3,5,4); C=[c for c in product(range(4),repeat=3) if 3*c[0]+3*c[1]+4*c[2]<=11]
p=(F(17,6),F(23,6),F(8,3));r=(F(9,4),F(15,4),F(35,12));q=tuple((a+b)/2 for a,b in zip(p,r));x=(5,7,14)
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
for c in C:
    if any(c):
        assert all(dot(w,c)-dot(t,c)<=max(t[i] for i,a in enumerate(c) if a) for t in (p,r))
assert dot(p,x)==dot(r,x)==dot(q,x)==F(235,3)
assert q[1]-max(dot(w,c)-dot(q,c) for c in C)==F(1,6)
B=((F(70,100),F(725,1000)),(F(76,100),F(795,1000)),(F(101,100),F(108,100)))
assert tuple((b-a)*200 for a,b in B)==x
assert B[1][1]*B[2][1]**2<1<B[2][0]**3
assert B[0][0]*F(80,100)>F(1,2) and B[2][1]*F(85,100)<1
for c in product(range(4),repeat=3):
    if sum(c)==3:
        assert (c in C and F(1)>__import__('math').prod(b**i for (a,b),i in zip(B,c))) or (c not in C and F(1)<__import__('math').prod(a**i for (a,b),i in zip(B,c)))
print(len(C),q,F(235,3),F(1,6),'full-band interval and payout inequalities exact')
