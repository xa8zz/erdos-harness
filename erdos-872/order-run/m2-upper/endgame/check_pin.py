from fractions import Fraction as F
from functools import lru_cache


def first_cross(word,cap):
    left=[];heads=[]
    for x in sorted(word,reverse=True):
        cap-=x;left.append(x)
        if x>cap:heads.append(tuple(left));left=[]
    assert not left and cap>0
    return heads,cap


@lru_cache(None)
def b(S,c):
    if not S:return 1
    if len(S)==1:return c//S[0]
    h,*q=S
    return max(k*b(tuple(q),c-k*h) for k in range(1,(c-sum(q))//h+1))


def check():
    from itertools import product
    E=[37]*28+[15]*12+[4]*4;t=sum(E);T=t+1;C=2*T+10;V=F(1,64);d=C-T-V
    h,u=first_cross([d,*E,F(1)],F(C))
    assert h==[(d,),tuple(E),(1,)] and u==V
    allS=[]
    for a,m,h,p in product(range(2),range(4),range(8),range(2)):
        S=(37,)*h+(15,)*m+(4,)*a+(1,)*p
        z=b(S,309)
        for q in [F(1,64),F(1,2),F(63,64)]:assert b(S,309+q)==z
        allS.append(S)
    l,h=F(18,1000),F(2,100)
    z=2*F(27,10)*l
    assert 2*z/(2+z)-2*h>F(52,1000)
    # e/(2 e^(3λ)) > R with λ<.02 and R≤1.02.
    assert F(27,20)*(1-3*h)>F(102,100)
    print('actual marked heads: lengths 1,44,1; nominal floor tests',len(allS)*3,'; analytic surplus constants passed')

if __name__=='__main__':check()
