from pathlib import Path
from math import floor,ceil
import sys

P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from build import *


def profile(v,V,w,W):
    lo=lambda x:floor(D*x)
    hi=lambda x:ceil(D*x)
    return [lo(1-V),hi(1-v),0,lo(v*(1-W)),hi(V*(1-w)),lo(v*w),hi(V*W),1,0]

def targeted(n,m,r, specs):
    np=8192;c=6;K=6
    ax=[power(F(i,np),-3,5) for i in range(np+1)]
    x=[power(F(i,n),7,5) for i in range(n+1)]
    xx=[(max(0,5*(e[0]-s[1])//7),up(5*(e[1]-s[0]),7)) for s,e in zip(x,x[1:])]
    vp=[(power(F(3*n+i+1,n),-7,5)[0],power(F(3*n+i,n),-7,5)[1]) for i in range(n)]
    ref={3:[110,170,240,300,400,520],4:[40,60,100,110,120,150]}[r]
    ref=[z*Q//10000 for z in ref]
    inp=' '.join(map(str,[n,m,c,np,len(specs),0,0,K,*[x for z in ax+xx+vp+[profile(*s) for s in specs] for x in z],*ref]))
    out=run([P/'rankN-width','8',str(r),str(m),'baseline']+(['align'] if r==3 else []),input=inp,text=True,capture_output=True,check=True)
    res=[list(map(int,x.split())) for x in out.stdout.splitlines()]
    e=exact_ranks(24000,r)[r][1]
    for i,row in enumerate(res):
        bm=up(ref[i]*mass_exact(e,2000*i,2000*(i+1)),Q)
        res[i]=[bm+y for y in row]
    return res

def compute(n3,m3,n4,m4):
    values=[]
    for j in range(24):
        v,V=F(j,48),F(j+1,48)
        values.extend([(v,V,F(0),F(1,24)),(v,V,F(1,24),F(1,6))])
    a=targeted(n3,m3,3,values);print('rank 3 rows finished',flush=True)
    b=targeted(n4,m4,4,values);print('rank 4 rows finished',flush=True)
    tail=list(map(int,(P.parent/'v2/tail-combined.out').read_text().split()))
    z=dict(grid=[n3,m3,n4,m4],bounds=[list(map(str,v)) for v in values],upper=[[u+v+t for u,v in zip(aa,bb)] for aa,bb,t in zip(a,b,tail)],rank3=a,rank4=b,tail=tail)
    (P/'highrows-v3-prime-fine.json').write_text(json.dumps(z))
    return z

if __name__=="__main__":
    run(["g++","-O3","-std=c++20",P/"rankN.cpp","-o",P/"rankN-width"],check=True)
    compute(64,24,28,14)
