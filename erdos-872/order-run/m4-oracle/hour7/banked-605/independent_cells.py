from fractions import Fraction as F
from functools import lru_cache
from sys import argv
P=10**22;Q=10**9;M=10**16
pg,dg,ag=map(int,argv[1:4])
def ceil(x):return -(-x.numerator//x.denominator)
def floor(x):return x.numerator//x.denominator
@lru_cache(None)
def powers(x):
    rhs=P**200*x.numerator**79//x.denominator**79
    if not rhs:return (F(),F())
    h=1<<((rhs.bit_length()+199)//200)
    while True:
        y=(199*h+rhs//h**199)//200
        if y>=h:break
        h=y
    assert h**200*x.denominator**79<=P**200*x.numerator**79<(h+1)**200*x.denominator**79
    return F(h,P),F(h+1,P)
def integral(l,h,k,lower):
    a,b=powers(h);c,d=powers(l)
    return F(200,79+200*k)*(h**k*(a if lower else b)-l**k*(d if lower else c))
rows=[]
def row(c,l,h,alo,ahi,blo,bhi,mass):
    v=floor(M*mass)
    if v>0:rows.append((c,floor(Q*l),ceil(Q*h),floor(Q*alo),ceil(Q*ahi),floor(Q*blo),ceil(Q*bhi),v))
# Split each original category equally in u: the policy only fixes the outer category edges.
assert pg%128==dg%32==ag%4==0 and dg%4==0
for s in range(128):
    a,b=F(s**3,2*128**3),F((s+1)**3,2*128**3)
    for j in range(pg//128):
        l=a+(b-a)*j/(pg//128);h=a+(b-a)*(j+1)/(pg//128)
        t0=integral(l,h,0,True);t1=integral(l,h,1,True)
        mass=t0/(1-l)+max(F(),t1-l*integral(l,h,0,False))/(1-l)**2
        row(s,l,h,1-h,1-l,0,0,mass)
for i in range(dg):
    l,h=F(i,3*dg),F(i+1,3*dg)
    width=(integral(l,h,1,True) if h<=F(1,4) else
           integral(l,h,0,True)-3*integral(l,h,1,False))/2
    for j in range(ag):
        v=[]
        for x in (l,h):
            den=min(x,1-3*x)/2
            for t in (F(j,ag),F(j+1,ag)):
                a=(1-x)/2+t*den
                v.append((a,1-x-a))
        abmax=v[0][0]*v[0][1]
        row(128+(i*32//dg)*4+j*4//ag,l,h,min(z[0] for z in v),max(z[0] for z in v),min(z[1] for z in v),max(z[1] for z in v),width/(ag*abmax))
print(len(rows))
for r in rows:print(*r)
