from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import prod
from pathlib import Path
from sys import argv

Q,H=10**12,10**18
m,b,t,n,mem,hg,db,fg=map(int,argv[1:])
def up(a,b):return -(-a//b)
def ceil(x):return up(x.numerator,x.denominator)
def rootint(z,den):
    if z==0:return 0
    a=1<<((z.bit_length()+den-1)//den)
    while True:
        x=((den-1)*a+z//(a**(den-1)))//den
        if x>=a:return a
        a=x
@lru_cache(None)
def powbox(j,n,a=13,scale=H):
    top=scale**32*j**a;bot=n**a
    r=rootint(top//bot,32)
    assert r**32*bot<=top<(r+1)**32*bot
    return r,r+(r**32*bot!=top)
base={}
for line in (Path(__file__).parent/'moment.txt').read_text().splitlines():
    k,lo,hi=line.split()
    base[k]=(F(lo),F(hi))
l=[0]*(n+1);r=[0]*(n+1)
l[n//2]=int(base['M-I'][0]*H);r[n//2]=ceil(base['M-I'][1]*H)
l[n]=int(base['M'][0]*H);r[n]=ceil(base['M'][1]*H)
def interval(j):
    a,b=powbox(n-j,n);x,y=powbox(n-j-1,n)
    return max(0,(a-y)*32*n//(13*(j+1))),up((b-x)*32*n,13*j)
for j in range(n//2,n-1):
    ll,rr=interval(j);l[j+1]=l[j]+ll;r[j+1]=r[j]+rr
for j in range(n//2-1,0,-1):
    ll,rr=interval(j)
    x=n*j//(n-j);y=up(n*(j+1),n-j-1)
    if x<=j:r[j]=r[j+1];continue
    l[j]=max(0,l[j+1]-up(r[y]*rr,H))
    r[j]=r[j+1]-l[x]*ll//H
    assert 0<=l[j]<=r[j]
h4=F(1)
for k in range(1,4):
    for x in combinations([F(1,2),F(1,4),F(1,8),F(1,8)],k):h4/=1+k**k*prod(x)
cms=[up((r[(j+1)*n//(2*t)]-l[j*n//(2*t)])*Q,H) for j in range(t)]
pu=[];pl=[]
for j in range(m//2):
    a,z=powbox(j,m);x,y=powbox(j+1,m)
    pu.append(up((y-a)*32*Q,13*H));pl.append(max(0,(x-z)*32*Q//(13*H)))
pt=[0]+[Q*H//powbox(j,m,19)[1] for j in range(1,m+1)]
print(m,b,t,n,ceil(Q*h4),mem,hg,db,fg)
for row in (cms,pu,pl,[Q*x//H for x in l],pt): print(*row)
