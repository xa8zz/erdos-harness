from fractions import Fraction as F
from sys import argv
from math import comb
Q=10**9; H=10**16
g,m,p,h=map(int,argv[1:])
print(g,m,p,h)
def ceil(x):return -(-x.numerator//x.denominator)
a=[F(1),F(1)]
for k in range(2,18):
    a.append((a[-1]+a[-2]/4)/(2**k-1))
C=[a[k]*k**k for k in range(1,len(a))]
C[-1]=2*(C[-1]+C[-2])
print(*[ceil(Q*c) for c in C])
def powbox(x):
    rhs=H**100*x.numerator**39//x.denominator**39
    lo,hi=0,H+1
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**100<=rhs:lo=mid
        else:hi=mid
    return lo,lo+(lo**100*x.denominator**39!=H**100*x.numerator**39)
w=g*m
for cap in [2,3]:
    pts=[Q*i*i//(cap*w*w) for i in range(w+1)]
    pwr=[powbox(F(t,Q)) for t in pts]
    for i in range(w):
        m0=Q*100*(pwr[i+1][0]-pwr[i][1])//(39*H)
        print(pts[i],pts[i+1],max(0,m0))
