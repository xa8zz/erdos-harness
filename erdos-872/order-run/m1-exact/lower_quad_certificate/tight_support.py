from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from sys import argv


Q=10**9


def enclose(xs):
    xs=tuple(xs)
    lo=min(xs)*Q
    hi=max(xs)*Q
    return lo.numerator//lo.denominator,-(-hi.numerator//hi.denominator)


def trimer_chart(tg,ta):
    split=((F(1,3),F(0)),(F(1),F(-4)),(F(1,2),F(-1)))
    for i,j in product(range(tg),range(ta)):
        u,v=F(i,4*tg),F(i+1,4*tg)
        s0,s1=F(j,ta),F(j+1,ta)
        A,B=(F(1,6),F(1,3)) if v<=F(1,6) else (F(2,3),F(-8,3))
        def a(z,s):
            return (1-z)/3+(A+B*z)*s
        def width(z,x):
            return min(3*x-1+z,z,1-3*z-x)/2
        if not any(width(v,a(v,s)) and (not u or width(u,a(u,s))) for s in (s0,s1)):
            continue
        poly={(z,a(z,s)) for z,s in product((u,v),(s0,s1))}
        for D,E in split:
            for z in (u,v):
                x=D+E*z
                if a(z,s0)<=x<=a(z,s1):poly.add((z,x))
            for s in (s0,s1):
                slope=B*s-F(1,3)
                if E!=slope:
                    z=(F(1,3)+A*s-D)/(E-slope)
                    if u<=z<=v:poly.add((z,D+E*z))
        if u<=F(1,6)<=v and a(F(1,6),s0)<=F(1,3)<=a(F(1,6),s1):
            poly.add((F(1,6),F(1,3)))
        yield i,j,[(z,x,(1-z-x)/2,width(z,x)) for z,x in sorted(poly)]


def trimer(tg,ta,tb):
    for i,j,poly in trimer_chart(tg,ta):
        widths=[(l,w) for _,_,l,w in poly]
        beats,casts=[],[]
        for k in range(tb+1):
            y=F(k,tb)
            beats.append(enclose(b+w*y for b,w in widths))
            casts.append(enclose(b-w*y for b,w in widths))
        for k in range(tb):
            yield i,j,k,(beats[k][0],beats[k+1][1],casts[k+1][0],casts[k][1])


def quad(nz,n3,n2=None,n1=None):
    n2=n3 if n2 is None else n2
    n1=n3 if n1 is None else n1
    @lru_cache(maxsize=40000)
    def corner(z,s3,s2,s1):
        t4=1+F(z,nz)
        t3=2+F(s3,n3)*(t4-1)
        t2=2+F(s2,n2)*(t3-1)
        t1=2+F(s1,n1)*(t2-1)
        R=F(1)
        a=[]
        for t in (t1,t2,t3,t4):
            a.append(R/t)
            R-=a[-1]
        return tuple(a)
    for z,s3,s2,s1 in product(range(nz),range(n3),range(n2),range(n1)):
        a=[]
        for i in range(4):
            is_lo_hi=tuple(k<4-i for k in range(4))
            j0=tuple(j+d for j,d in zip((z,s3,s2,s1),is_lo_hi))
            j1=tuple(j+1-d for j,d in zip((z,s3,s2,s1),is_lo_hi))
            lo,hi=corner(*j0)[i],corner(*j1)[i]
            assert lo<=hi
            a.extend(enclose((lo,hi)))
        yield (z,s3,s2,s1),tuple(a)


def fix(raw,old,dst):
    with open(raw) as f,open(old) as g,open(dst,"w") as out:
        n=int(next(f))
        assert n==int(next(g))
        print(n,file=out)
        tg,ta,tb,nz,n=288,48,12,48,16
        ts,qs=trimer(tg,ta,tb),quad(nz,n)
        cnt=0
        for x,y in zip(f,g,strict=True):
            z=list(map(int,x.split()))
            w=list(map(int,y.split()))
            assert z[:-1]==w[:-1]
            if z[10]:
                (iz,is3,*_),p=next(qs)
                assert z[0]==288+iz*8//nz*2+is3*2//n
                for h in range(4):
                    assert z[3+2*h]<=p[2*h]<=p[2*h+1]<=z[4+2*h]
                z[3:11]=p
            elif z[8]:
                i,j,k,p=next(ts)
                assert z[0]==256+((i*8//tg)*2+j*2//ta)*2+k*2//tb
                for h in range(2):
                    assert z[5+2*h]<=p[2*h]<=p[2*h+1]<=z[6+2*h]
                z[5:9]=p
            print(*z[:-1],w[-1],file=out)
            cnt+=1
        assert cnt==398784
        assert next(ts,None) is None and next(qs,None) is None


if __name__=="__main__":
    fix(*argv[1:])
