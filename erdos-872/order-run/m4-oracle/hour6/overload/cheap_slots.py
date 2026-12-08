from fractions import Fraction as F
from math import comb


def balanced(n,d):
    if n<d:return 0
    x,q=divmod(n,d)
    return x**(d-q)*(x+1)**q


def test(k,l,r,w):
    m=r-l;u=w+1;C=r*(k*u+1);t=r+m*w
    values=[balanced(H,m)*balanced(C-u*H,l) for H in range(m,(C-l)//u+1)]
    B=max(values)
    load=F(comb(r,l)*k**m,B)
    assert k*t<C and load>1
    assert k**m*comb(r,l)*100>110*B
    print("k/l/r/w",k,l,r,w,"band",F(t,C),"opt heavy",m+values.index(B),
          "load lower",int(load*10**10),"/ 10^10")


if __name__=="__main__":
    for p in [(2,13,1000,30),(2,16,1000,24),(3,20,1600,22),(4,32,1300,8)]:
        test(*p)
