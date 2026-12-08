from fractions import Fraction as F
from check_ternary_energy import Q, root

def pin_check(K):
    degree=37*K
    def decreases(n):
        return (n+1)**degree > 2*n**degree
    lo,hi=1,100* K
    while hi-lo>1:
        mid=(lo+hi)//2
        if decreases(mid):lo=mid
        else:hi=mid
    exact=hi
    chosen=1+53*K
    assert (exact+1)**degree <= 2*exact**degree
    assert exact**degree >= 2*(exact-1)**degree
    cost=F(exact,chosen*1)*F(10000,10001)
    assert cost**degree * F(2)**(chosen-exact)<1
    # Direct outward interval for diagnostic.
    zlo,zhi=root(degree,2,1)
    exp=chosen-exact
    rlo=F(exact,chosen)*F(zhi if exp<0 else zlo,Q)**exp
    rhi=F(exact,chosen)*F(zlo if exp<0 else zhi,Q)**exp
    assert 1<=rlo<=rhi<F(10001,10000)
    print("pin tick 1/"+str(K),"optimal count",exact,"integer-complement count",chosen,
          "defect enclosure scaled 10^12:",rlo*10**12//1,-((-rhi*10**12)//1))

if __name__=="__main__":
    pin_check(32)
    pin_check(64)
    assert F(101920,100000)*F(10001,10000)<F(1020,1000)
    # Exact lower singleton margin using λ∈(.0187,.0188), e∈(2.718,2.719),
    # already proved in check_pin_residue.py.
    margin=F(2718,1000)*F(187,10000)*(1-F(188,10000)*F(89,100))/F(102,100)
    assert margin>F(488,10000)>F(2,45)
    # Falling middle multiplicity from 4 to <=3 has a positive fixed defect
    # at the dominant copy breakpoint.
    assert F(4,3)**37>2**15
    print("nominal pin rounding, Lp<=1.020 Dp and linear repair margin passed")
    print("certified singleton coefficient / 1.020 lower:",margin)
