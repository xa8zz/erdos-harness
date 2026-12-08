from itertools import combinations,product
from math import gcd,isqrt,prod
from check_stock_minimax import bellman,dot,menu


def mersenne(p):
    assert all(p%k for k in range(2,isqrt(p)+1))
    m=2**p-1;s=4
    for _ in range(p-2):
        t=s*s-2;t=(t&m)+(t>>p);s=t-m if t>=m else t
    assert s==0
    return m


def anchor(m,k):
    z=k*m+1
    assert m*m>z and pow(2,z-1,z)==1 and gcd(pow(2,k,z)-1,z)==1
    return z


def main():
    m=mersenne(11213);D=[anchor(m,11291722),anchor(m,8021310)];M=[32,45]
    R=100000;N=32*D[0]*R**2;w=(6,4,5);x=(4,4,5)
    assert all(v*r*R**2<=N and 100*N<101*v*r*R**2 for v,r in zip(D,M))
    assert prod(D)>N
    stocks=[[],[]];support=[{2,D[0]},{3,5,D[1]}];tagset=set();exterior=set();hits=0;divs=0
    for i,(lo,hi) in enumerate([(9000,9400),(10900,11300),(690000,690500)]):
        primes=[p for p in range(lo,hi+1) if all(p%a for a in range(2,isqrt(p)+1))]
        assert len(primes)>=2*x[i]
        for j in range(2):
            t=primes[j:2*x[i]:2];stocks[j].extend((p,i) for p in t);support[j].update(t)
    assert support[0].isdisjoint(support[1])
    for j in range(2):
        d,r=D[j],M[j];ds=[s for s in range(1,r+1) if r%s==0];assert len(ds)==6
        for p,i in stocks[j]:
            tagset.update(d*p*s for s in ds[:w[i]])
        for k in [1,2,3]:
            for group in combinations(stocks[j],k):
                ps=[p for p,_ in group];legal=k==1 or (k==2 and any(i!=2 for _,i in group))
                assert (d*prod(ps)<=N)==legal
                if not legal:continue
                assert d*r*prod(ps)<=N
                if {i for _,i in group}=={0,2}:
                    exterior.update(d*s*prod(ps) for s in ds)
                hits+=1
                for z in [1,d]:
                    for s in ds:
                        for used in range(k+1):
                            for take in combinations(ps,used):
                                b=z*s*prod(take);assert (d*r)%b==0 or any(b%p==0 for p in ps)
                                if (d*r)%b and b not in ps:assert any(b>p and b%p==0 for p in ps)
                                divs+=1
    assert len(tagset)==2*dot(w,x)
    assert min(tagset)*(2*11212)**2>9*N and max(tagset)<=N
    assert exterior.isdisjoint(tagset) and len(exterior)==2*4*5*6
    assert min(exterior)*(2*11212)**2>9*N and max(exterior)<=N
    C=menu([(2,0,0),(0,2,0),(1,1,0),(1,0,1),(0,1,1)]);V=bellman(C,w,x)
    def after(y,c):return tuple(a-b for a,b in zip(y,c))
    def start(y):return max(dot(w,c)+V[after(y,c)] for c in C if all(a>=b for a,b in zip(y,c)))
    first=start(x);double=max(dot(w,c)+start(after(x,c)) for c in C)
    lower=max(min(dot(w,c)+start(after(x,c)),dot(w,c)+first) for c in C)
    assert (V[x],first,double)==(39,45,50) and lower==double
    print(N.bit_length(),"bit literal board;",len(tagset),"unit upper-shell tags;",
          hits,"real rich single/pairs;",divs,"concrete divisor checks;",
          len(exterior),"unmarked tight-row targets; empty S-first",first,"empty P-first",double)


if __name__=="__main__":main()
