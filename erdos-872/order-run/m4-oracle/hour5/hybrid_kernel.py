from fractions import Fraction as F
from functools import lru_cache
from sys import argv

S=10**21
d=F(3,8); U=F(99,200)
N=int(argv[1]) if len(argv)>1 else 25000
L=2000; cap=1<<(L+30)
def ceil(x):return -(-x.numerator//x.denominator)
def upper(x):return F(ceil(S*x),S)
def lower(x):return F((S*x).numerator//(S*x).denominator,S)
def powbox(x):
    n=S**8*x.numerator**3//x.denominator**3
    if not n:return F(),F(1,S)
    h=1<<((n.bit_length()+7)//8)
    while True:
        l=(7*h+n//h**7)//8
        if l>=h:break
        h=l
    assert h**8*x.denominator**3<=S**8*x.numerator**3<(h+1)**8*x.denominator**3
    return F(h,S),F(h+1,S)
@lru_cache(maxsize=5)
def avg(t):
    v=s=F(1)
    for j in range(1,49):
        v*=t*(d+j-1)/j
        s+=v*d/(d+j)
    return lower(s)
def p_over(n):
    inv=1/(U*(n+1))
    cutoff=min(U,1-inv)
    if cutoff<=0:return F()
    prefix=F(1) if cutoff==U else powbox(cutoff/U)[1]
    return upper(prefix*(1-powbox(inv)[0]*avg(cutoff)))

total=0
for n in range(2,N+1):
    y=F(1,n*(n+2))
    coef=y-y*y/2+y**3/3-y**4/4+y**5/5
    total+=ceil(S*coef*p_over(n))
first=upper(F(total,S)+F(1,N+1))
m=lambda k:d*U**k/(d+k)
mean=m(1)
e=lower(sum(m(k)/k for k in range(1,61)))
q=upper(sum(m(k) for k in range(1,61))+m(61)/(1-U))
second=upper((1-mean)*(mean**2/(1-U**2)+q*mean))
remote=upper(q*(1-mean)*(2*mean)**2/(1-2*mean))
z=e-first-second-remote
base=lower((powbox(U)[0]/d)*(1+z+z*z/2+z**3/6))
geometric=(2*U)**(L+1)/((1-U)*(1-2*U))
rd=(1-geometric)*(1-F((1<<L)-1,cap+1))
rs=1-geometric-2*((1<<L)-1)/((1-U)*cap)
loss=1-min(rd,rs)
neg=upper(q*(1-mean)/(1-2*mean)+loss/(1-loss))
out=lambda x: f"{(x*S).numerator//(x*S).denominator}/{S}"
print('singleton log cost upper',out(first))
print('second cost upper',out(second),'all subsequent upper',out(remote))
print('Jensen entropy lower',out(e),'base pressure lower',out(base))
print('distance hybrid lower',out(lower(base*rd)))
print('physical-scale hybrid lower',out(lower(base*rs)))
print('hybrid negative log upper',out(neg))
assert neg<F(233,1000)
assert min(rd,rs)*base>F(2008920526025,10**12)
