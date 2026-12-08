from fractions import Fraction
from sys import argv

from dimer_sign_row import L
from tilt_slope import upper_slope
from trimer_rows import check


if __name__=="__main__":
    p,c,b,f,target,*prime=argv[1:]
    gain=check(p,c,True,b)
    slope=upper_slope(p,f,int(prime[0]) if prime else 0)
    margin=Fraction(gain)-(Fraction("0.602")-Fraction(target))*slope
    print("directed stationary slope upper:",Fraction(slope,L))
    print("fixed-law crossing upper:",Fraction("0.602")-Fraction(gain,slope))
    print("at c =",target,"directed log surplus >=",margin/L)
    if margin>0:
        print("strict pressure lower bound:",2+2*margin/L)
    else:
        raise SystemExit(1)
