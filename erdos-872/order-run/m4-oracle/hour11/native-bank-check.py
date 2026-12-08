from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
from sys import argv

Q,H=10**9,1<<28
src=Path(argv[1])
dims=(96,32,16,16)
rng=Random(60233)
def ts(p):
    z,s3,s2,s1=p
    h=1+z
    c=2+s3*(h-1)
    b=2+s2*(c-1)
    return 2+s1*(b-1),b,c,h
def atoms(t):
    rem=1
    a=[]
    for v in t:
        a.append(rem/v)
        rem-=a[-1]
    return a,rem
def cap(ks,l,h):
    z=0
    for k,lo,hi in zip(ks,l,h):
        g=(1-k)*Q
        t=hi if z+g>=0 else lo
        if t==H:return None
        z=(t*z+g*H)//(t-H)
    return Q+z
cells={tuple(rng.randrange(d) for d in dims) for _ in range(75)}
cells.update(product(*[(0,d-1) for d in dims]))
nc=nb=direct=transfer=sent=0
for c in cells:
    point=lambda ds:tuple((F(x)+y)/n for x,y,n in zip(c,ds,dims))
    ds=[ts(point(v)) for v in product((0,1),repeat=4)]
    lo=[int(x*H) for x in ds[0]]
    hi=[-int(-(x*H)//1) for x in ds[-1]]
    grid=[atoms(t) for t in ds]+[atoms(ts(point([F(rng.randrange(1,1000),1000) for _ in dims]))) for _ in range(3)]
    for axis in range(4):
        mixed=tuple(int(j<4-axis) for j in range(4))
        low=atoms(ts(point(mixed)))[0][axis]
        high=atoms(ts(point(tuple(1-z for z in mixed))))[0][axis]
        assert all(low<=a[axis]<=high for a,_ in grid)
    nc+=len(grid)
    for _ in range(32):
        k=tuple(rng.choice((0,0,0,1,1,1,2,3,4,8)) for _ in dims)
        z=cap(k,lo,hi)
        if z is None:sent+=1;continue
        for a,u in grid:
            raw=1-sum(x*y for x,y in zip(a,k))
            if z>=0:assert raw>=0;direct+=1
            if u:
                assert z*u<=Q*raw
                transfer+=1
        nb+=1
subs=(640,576,512,384,256,160,96,64,40,24)
grid=[];start={}
for j in reversed(range(len(subs))):
    start[j]=len(grid)
    m=subs[j]
    grid.extend(-(-(Q*(m+k))//(m<<(j+1))) for k in range(m))
grid.append(Q)
checks={x+off for x in grid for off in (-1,0,1) if 0<x+off<=Q}
checks.update(rng.randrange(1,Q+1) for _ in range(120000))
for y in checks:
    if y<grid[0]:continue
    j=min(len(subs)-1,(Q//(y-1)).bit_length()-1)
    m=subs[j]
    k=(y-1)*m*(1<<(j+1))//Q-m+1
    if j and k>=m:
        j-=1;m=subs[j]
        k=max(0,(y-1)*m*(1<<(j+1))//Q-m+1)
    assert start[j]+k==bisect_left(grid,y)
gain=F(94941418874,10**14);slope=F(319937273165581,10**14)
for c in ('0.6018','0.601704'):
    g=gain-(F('.602')-F(c))*slope
    print(c,'surplus',g,'pressure',2+2*g)
print('zero lower-surplus endpoint',F('.602')-gain/slope)
print('grid tests',len(checks),'quad points',nc,'banks',nb,'direct positive tests',direct,'transfer tests',transfer,'singular skips',sent)
