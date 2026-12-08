from fractions import Fraction as F
from math import ceil

M, N, S = 512, 120, 10**15


def up(a,b):
    return -(-a//b)


def upper_root(n,d,q,guess):
    k=max(0,ceil(guess))
    while k**q*d < n:
        k+=1
    while k and (k-1)**q*d >= n:
        k-=1
    assert (k==0 or (k-1)**q*d<n) and k**q*d>=n
    return k


def kernel(i, discount=True):
    d=2**(i//M) if discount else 1
    e=d+1 if discount else 1
    n=S**100 * 2**40 * d**60
    dv=(M+i)**79 * i**21 * e**60
    return upper_root(n,dv,100,S*2**.4*((M+i)/i)**.21*(d/e)**.6/(M+i))


def compute():
    y=upper_root(S**5*4,1,5,S*2**.4)
    u=[upper_root(S**100*i**79,(M+i)**79,100,S*(i/(M+i))**.79)
       for i in range(M+1)]
    f=[0]*((N+1)*M+1)
    for i in reversed(range(M)):
        z=max(0,u[i]-1)
        f[i]=f[i+1]+up(y*100*(u[i+1]-z)*(M+i+1),79*M*S)
    first=f[0]
    j0=12*M
    W=[0]*M+[kernel(i) for i in range(M,j0)]
    raw=kernel(j0,False)
    W.extend(up(raw*(M+j0),M+i) for i in range(j0,len(f)))
    # Positive weighted supremum contraction on the infinite index grid.
    # H_i = (10M/(10M+9))**max(0,i-M).  Return ratios in units S.
    P, Q = 10*M,10*M+9
    g=[S]
    for i in range(M):
        g.append(up(g[-1]*Q,P))
    J=4*M
    R=up(kernel(J,False)*g[M]*Q,S*(Q-P))
    rho=R
    for i in reversed(range(M,J)):
        R=up(R*P,Q)+up(W[i]*g[min(M,i-M)],S)
        rho=max(rho,R)
    assert rho <= 93*S//100
    rf=F(93,100)
    tail=up(first*rf.numerator**N*rf.denominator,
            rf.denominator**N*(rf.denominator-rf.numerator))

    disc2=upper_root(S**5*4**3,5**3,5,S*(4/5)**.6)
    disc3=upper_root(S**5*3**3,5**3,5,S*(3/5)**.6)
    total=0
    for r in range(1,N+1):
        d = S if r==1 else disc2 if r==2 else disc3
        total += up(f[0]*d,S)
        n=[0]*len(f)
        for i in reversed(range(M,(r+1)*M)):
            n[i]=n[i+1]+up(W[i]*f[i-M],S)
        n[:M]=[n[M]]*M
        f=n
    cost=up(total+tail,2)
    print("scale",S,"grid",M,"rank through",N)
    print("first",first,"rho",rho,"finite sum before /2",total,"tail before /2",tail)
    print("I_fractional<=",cost,"/",S)
    assert cost<S


if __name__=="__main__":
    compute()
