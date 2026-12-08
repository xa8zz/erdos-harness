from fractions import Fraction as F
from functools import cache
from itertools import permutations
from math import ceil,prod


edges=((0,1),(0,2,3),(1,2,4))
forms=((1,0,0),(0,1,0),(-1,-1,1),(1,2,-1),(2,1,-1))


def linear(counts,indices):
    return tuple(sum(q*forms[i][j] for q,i in zip(counts,indices)) for j in range(3))


def value(v,p):return v[0]*p[0]+v[1]*p[1]+v[2]


def clip(poly,h):
    if not any(h):return ()
    if not poly:return ()
    out=[]
    x=poly[-1];vx=value(h,x)
    for y in poly:
        vy=value(h,y)
        if (vx<0<vy) or (vy<0<vx):
            t=F(vx,vx-vy);out.append(tuple(a+t*(b-a)for a,b in zip(x,y)))
        if vy>=0:out.append(y)
        x,vx=y,vy
    if len(out)<3:return ()
    if not sum(x[0]*y[1]-x[1]*y[0]for x,y in zip(out,out[1:]+out[:1])):return ()
    return tuple(out)


@cache
def frontier(b,r):
    if r==1:return ((b+1,),)
    v=[]
    for i in range(1,b+2):
        for q in frontier(b//i,r-1):
            zz=(i,)+q;p=prod(zz)
            if all(p//t*(t-1)<=b for t in zz):
                v.append(zz)
    return tuple(v)


def search(k,target):
    raw=tuple(prod(k[i]for i in e)for e in edges);budget=linear(k,range(5))
    init=((F(0),F(0)),(F(1),F(0)),(F(0),F(1)))
    for h in forms:init=clip(init,h)
    @cache
    def region(spec):
        if not spec:return init
        g=region(spec[:-1]);idx,b=spec[-1]
        for q in frontier(b,len(edges[idx])):
            if not g:break
            h=tuple(x-y for x,y in zip(linear(q,edges[idx]),budget))
            g=clip(g,h)
        return g
    tests=0
    def test(spec):
        nonlocal tests
        tests+=1;g=region(spec)
        if not g:return None
        u,v=(sum(x[i] for x in g)/len(g)for i in (0,1))
        assert min(value(h,(u,v))for h in forms)>0
        for j,b in spec:
            assert all(value(linear(q,edges[j]),(u,v))>value(budget,(u,v))for q in frontier(b,len(edges[j])))
        return (u,v,1-u-v),spec
    for i,j,h in permutations(range(3)):
        for bi in range(raw[i],ceil(3*raw[i]/target)):
            A=((i,bi),)
            rem=target-F(raw[i],bi)
            if rem<=0:
                w=test(A)
                if w:return tests,w
                continue
            if not region(A):continue
            for bj in range(raw[j],ceil(2*raw[j]/rem)):
                B=A+((j,bj),);tail=rem-F(raw[j],bj)
                if tail<=0:spec=B
                else:
                    if not region(B):continue
                    bh=ceil(raw[h]/tail)-1
                    if bh<raw[h]:continue
                    spec=B+((h,bh),)
                w=test(spec)
                if w:return tests,w
    return tests,None


if __name__=="__main__":
    import sys
    t=int(sys.argv[1])if len(sys.argv)>1 else 6
    target=F(sys.argv[2])if len(sys.argv)>2 else F(1)
    print("donor",t,"strict target",target,search((1,1,1,1,t),target),flush=True)
