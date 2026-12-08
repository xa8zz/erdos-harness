#!/usr/bin/env python3
"""Exact same-rank two-choice family; minimization over every positive cost ratio."""
from fractions import Fraction as F
from math import comb, prod, gcd, lcm
from functools import cache
from pathlib import Path
import json
import sys


@cache
def balanced(total,count):
    if count==0:return 1
    if total<count:return 0
    q,r=divmod(total,count)
    return q**(count-r)*(q+1)**r


@cache
def first_total(count,lower_product):
    """Least total count whose balanced product reaches lower_product."""
    if lower_product<=1:return count
    hi=count
    while balanced(hi,count)<lower_product:hi*=2
    lo=count-1
    while hi-lo>1:
        mid=(lo+hi)//2
        if balanced(mid,count)>=lower_product:hi=mid
        else:lo=mid
    return hi


def capacity(n,l,w,a=1):
    """Exact maximum product for one support at nominal equal light costs."""
    C=n*(w+2*a);V=w+a
    best=0;arg=None;rows=[]
    for h in range(n-l,(C-l*a)//V+1):
        p=(C-h*V)//a
        value=balanced(h,n-l)*balanced(p,l)
        rows.append((h,p,value))
        if value>best:best=value;arg=(h,p)
    return best,arg,rows


def interval(n,l,B):
    """Open range of w/a for which the exact integer cap is <=B."""
    lo=F(0);hi=None;L=None;U=None
    for h in range(n-l,2*n-l+1):
        H=balanced(h,n-l)
        p=first_total(l,B//H+1)
        # Need (n-h)*w/a+2*n-h < p.
        if h==n:
            if n>=p:return None
        elif h<n:
            q=F(p-2*n+h,n-h)
            if hi is None or q<hi:hi=q;U=(h,p)
        else:
            q=F(2*n-h-p,h-n)
            if q>lo:lo=q;L=(h,p)
        if hi is not None and hi<=lo:return None
    if hi is None:raise ValueError((n,l,B))
    return lo,hi,L,U


def minimum(n,l):
    lo,hi=0,capacity(n,l,1,1)[0]
    while hi-lo>1:
        mid=(lo+hi)//2
        if interval(n,l,mid) is None:lo=mid
        else:hi=mid
    v=interval(n,l,hi)
    assert v
    x=(v[0]+v[1])/2;w,a=x.numerator,x.denominator
    best,arg,rows=capacity(n,l,w,a)
    assert best==hi
    return best, (w,a), v, arg


def minimize(N):
    count=0
    for n in range(2,N+1):
        hits=[]
        for l in range(1,n):
            count+=1;M=comb(n,l);r=interval(n,l,M-1)
            if r is not None:
                B,(w,a),region,arg=minimum(n,l)
                hits.append(dict(n=n,l=l,w=w,a=a,capacity=B,number=M,
                                 load=str(F(M,B)),interval=[str(x) for x in region[:2]],arg=arg))
        if hits:
            print("first rank with overload",n,"exact ratios tested",count,flush=True)
            print(json.dumps(hits,indent=2),flush=True)
            return hits
    print("none through",N,"exact ratios tested",count,flush=True)
    return []


def main():
    # Concise concrete witness and every heavy-total cap row.
    n,l,w,a=48,12,2,1
    B,arg,rows=capacity(n,l,w,a)
    M=comb(n,l)
    assert B==2**36 and M>B and arg==(48,48)
    print("explicit",n,l,w,a,"C",n*(w+2*a),"sides",M,"cap",B,"load",F(M,B),float(F(M,B)),flush=True)
    print("all heavy-total rows",rows,flush=True)
    ans=minimize(int(sys.argv[1]) if len(sys.argv)>1 else 100)
    Path(__file__).with_name("minimum-rank.json").write_text(json.dumps(ans,indent=2)+"\n")


if __name__=="__main__":main()
