from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from sys import argv
from os import getenv

Q=10**9
PC=list(map(F,["0","1/128","1/32","1/12","1/6","1/4","1/3","5/12","1/2"]))
ZC=list(map(F,["0","1/16","1/6","1/3","1/2"]))


def grid(cuts,n):
    return [a+(b-a)*j/n for a,b in zip(cuts,cuts[1:]) for j in range(n)]+[cuts[-1]]


def profiles(refine=1):
    out={}
    def add(key,known,rest):
        assert min(*known,rest)>=0 and sum(known)+rest<=1
        out[key]=([int(a*Q) for a in known],int(rest*Q))
    pc=grid(PC,refine);zc=grid(ZC,(refine+1)//2)
    for j,(l,h) in enumerate(zip(pc,pc[1:])):
        for k,(a,b) in enumerate(zip(zc,zc[1:])):add(("p",j,k),[1-h,l*(1-b)],l*a)
        add(("p",j,"d"),[1-h,l/3],l/2)
        add(("p",j,"h"),[1-h],l)
    for i in range(6):
        a,b=F(i,12),F(i+1,12)
        add(("h",i),[a],1-b)
        for k in range(3):
            l,h=F(k,9),F(k+1,9)
            y=max((1-b)/2,1-h-b)
            if a+y+l<=1:add(("d",i,k),[a,y],l)
    return out


def encode(key):return ":".join(map(str,key))


def hits(l,h,cut):return tuple(j for j,(x,y) in enumerate(zip(cut,cut[1:])) if x<h and l<y)


def ycodes(z,refine=1):
    r,l,h,a,b=z
    if r==-1:return ("h",a)
    if r==1:return ("p",hits(F(l,Q),F(h,Q),grid(PC,refine)))
    return ("d",hits(F(a,Q),F(b,Q),[F(i,12) for i in range(7)]),hits(F(l,Q),F(h,Q),[F(i,9) for i in range(4)]))


def zcodes(z,refine=1):
    if z[0]!=1:return ("d" if z[0]==2 else "h",)
    return hits(F(z[1],Q),F(z[2],Q),grid(ZC,(refine+1)//2))


def indices(y,z,rows):
    if y[0]=="h":return [encode(y)]
    if y[0]=="p":return [encode(("p",j,k)) for j,k in product(y[1],z)]
    return [encode(("d",j,k)) for j,k in product(y[1],y[2]) if encode(("d",j,k)) in rows]

def axes(key,refine):
    if key[0]=="h":return [(F(key[1],12),F(key[1]+1,12))]
    if key[0]=="d":
        _,j,k=key;l,h=F(j,12),F(j+1,12);ul,uh=F(k,9),F(k+1,9)
        return [(l,h),(max(F(1,2),1-uh/(1-h)),min(1,1-ul/(1-l)))]
    _,j,k=key
    pc=grid(PC,refine);l,h=1-pc[j+1],1-pc[j]
    if k=="h":return [(l,h)]
    if k=="d":return [(l,h),(F(1,3),F(1,2))]
    zc=grid(ZC,(refine+1)//2)
    return [(l,h),(1-zc[k+1],1-zc[k])]


if __name__=="__main__":
    refine=int(getenv("M1_HIGH_REFINE","1"));pp=profiles(refine)
    if part:=getenv("M1_PROFILE_PART"):
        k,n=map(int,part.split("/"));pp={z:v for j,(z,v) in enumerate(pp.items()) if j%n==k}
    if argv[1]=="inputs":
        print(len(pp))
        for a,u in pp.values():print(len(a),*a,*([0]*(2-len(a))),u)
    elif argv[1]=="axes":
        print(len(pp))
        for k in pp:
            v=axes(k,refine);print(len(v),*(n for lo,hi in v for n in (int(lo*Q),(hi*Q).__ceil__())),*([0,0]*(2-len(v))))
    else:
        lines=Path(argv[2]).read_text().splitlines()
        types=None
        if len(lines)>len(pp):
            n=int(lines[0]);types=[list(map(int,x.split())) for x in lines[1:n+1]];lines=lines[n+1:]
        assert len(lines)==len(pp)
        vals={encode(k):list(map(int,s.split())) for k,s in zip(pp,lines)}
        assert all(len(v)==(len(types) if types else 6) for v in vals.values())
        obj=dict(c=str(F(argv[1])),rows=vals,types=types)
        if refine!=1:obj["refine"]=refine
        Path(argv[3]).write_text(json.dumps(obj)+"\n")
