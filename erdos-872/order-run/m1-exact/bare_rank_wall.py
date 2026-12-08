"""Directed spectral obstruction to bare all-arity end-drift moments."""

from fractions import Fraction as F


def wall(n=128, hi=14):
    # t_i in [2,hi], t_i <= t_{i+1}+1 when constructing toward the big end.
    N=(hi-2)*n; S=10**12
    mass=[]
    for j in range(N):
        z=F(2*n+j,n);h=z+F(1,n)
        # c>=1/2; (1-1/s)^(1-c) >= sqrt(1-1/s) >= 2(s-1)/(2s-1).
        g=F(2,n)*2*(z-1)/((2*z-1)*h)
        mass.append(int(g*S))
    v=[1.]*N
    for _ in range(80):
        a=[0.]
        for w,y in zip(mass,v):a.append(a[-1]+w*y/S)
        v=[a[min(N,j+n)]/a[n] for j in range(N)]
    h=[round(x*10**9) for x in v]
    a=[0]
    for w,y in zip(mass,h):a.append(a[-1]+w*y)
    k=min(a[min(N,j+n)]*10**9//(S*h[j]) for j in range(N))
    assert k>10**9
    return k


if __name__=="__main__":
    print("bare 2^r u tilted rank transfer has rho >=",f"{wall()}/1000000000")
