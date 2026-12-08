from fractions import Fraction as F
from math import comb

def balanced(total,coords):
    q,r=divmod(total,coords)
    return q**(coords-r)*(q+1)**r
b=max(balanced(h,36)*balanced(192-3*h,12) for h in range(36,61))
n=comb(48,12)
assert b==2**36<n
print('uniform per-mark log increment >=', (F(1,b)-F(1,n))/(1+F(1,b)))
C=F(385,2);e=F(1,10**4);u0,u1=F(25,10000),F(3,1000)
t0,t1=F(120,C),(120+48*e)/C
assert (192+96*e)<C and 192+192*e<C<193
assert F(3+e,C)<1-u1-t1<=1-u0-t0<F(1,2)
assert 12/C>(3+e)/C and (1+e)/C<1/C+u0 and 1/C>u1
for s in (F(519,1000),F(521,1000),F(959,1000),F(961,1000)):
    cap=max(F(19,9)//s,2*(1//s))
    assert cap==(4 if s<F(3,4) else 2)
print('Hamming root window and unbounded-arity two-site oscillation verified')
