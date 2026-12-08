from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import isqrt
from means import Mean,bits


def fair(g):
    @cache
    def get(m):
        if not m:return F(0)
        left=max(g.weight(g.down[i]&m)+get(m&~g.down[i]) for i in bits(m) if g.up[i]&m==1<<i)
        right=min(get(m&~g.up[i]) for i in bits(m) if g.down[i]&m==1<<i)
        return (left+right)/2
    return get


def main():
    P=[2,3,5,7,11]
    A=[1]+P+[x*y for x,y in combinations(P,2)]
    g=Mean(max(A));r=fair(g);m=sum(1<<(x-1) for x in A)
    expected=[(F(9,2),F(9,2),F(143,32)),(0,5,F(79,16)),(F(15,8),F(49,8),F(25,4))]
    for u,row in zip([m,m&~g.down[5],m&~1],expected):
        assert (*g.get(u)[2:],r(u))==row
    n=12317
    primes=[p for p in range(101,n+1) if all(p%v for v in range(2,isqrt(p)+1))]
    assert primes[:6]==[101,103,107,109,113,127]
    assert primes[3]*primes[4]<=n<primes[0]*primes[5]
    assert primes[0]*primes[1]*primes[2]>n
    z=len(primes)-5
    edge=4+F(5)+F(z,2);leaf=2+F(49,8)+F(z-1,2)
    rf=4+F(79,16)+F(z,2);rl=2+F(25,4)+F(z-1,2)
    assert edge>leaf and edge/2>=F(15,8) and rf>rl
    assert edge/2-rf/2==F(1,32)
    print("full squarefree B=100,n=12317: extra leaves",z,"mean",edge/2,"fair",rf/2,"gap",edge/2-rf/2)


if __name__=="__main__": main()
