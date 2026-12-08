from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import prod
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import locked_transfer as lt
from global_triples import ceil_power, h4, interval, omega_cells, euler_box, prime_moment
from pair_coupon_certificate import Q as CQ, up
from coupon_certificate import Box

Q=10**12
D=1<<30


@lru_cache(None)
def power(x,p,q):
    if not x:
        return (0,0)
    if p<0:
        x=1/x;p=-p
    h=int(Q*ceil_power(x,p,q,Q))
    return h-1,h

def rank3_inputs(n,m,c,np,K,b,mm,db,pg):
    profiles=[];group=[]
    cuts=[0,1,3,6,12,24,40,60,72] if pg==8 else [i*72//pg for i in range(pg+1)]
    bounds=lambda a,b,hi:((D*a).__floor__(),(D*b).__ceil__(),int(hi))
    for a in range(c):profiles.append(bounds(F(a,2*c),F(a+1,2*c),True))
    for a in range(c):profiles.append(bounds(F(a,2*c),F(a+1,2*c),False))
    for r,s in zip(cuts,cuts[1:]):profiles.append(bounds(1-F(s,144),1-F(r,144),False))
    group.extend(range(c));group.extend(c+a for a in range(c) for _ in range(db))
    for j in range(b):
        g=next((i for i,(r,s) in enumerate(zip(cuts,cuts[1:])) if F(r,72)<=F(j,b)<F(s,72) and F(j+1,b)<=F(s,72)),None)
        if g is None:
            raise ValueError('prime type straddles child classes; choose compatible pg')
        group.extend([2*c+g]*(mm+1))
    a=[power(F(i,np),-3,5) for i in range(np+1)]
    x=[power(F(i,n),7,5) for i in range(n+1)]
    xx=[(max(0,5*(e[0]-s[1])//7),up(5*(e[1]-s[0]),7)) for s,e in zip(x,x[1:])]
    vp=[(power(F(3*n+i+1,n),-7,5)[0],power(F(3*n+i,n),-7,5)[1]) for i in range(n)]
    flat=' '.join(map(str,[n,m,c,np,len(profiles),(Q*h4()).__floor__(),(Q*h4()).__ceil__(),K,*[x for z in a+xx+vp+profiles for x in z]]))
    return flat,group

def rank_caps(cm,lc,hc,r):
    pc=[0]+[power(F(i,cm),-3,5) for i in range(1,cm+1)]
    caps={2:(lc[:cm//2+1],hc[:cm//2+1])}
    for k in range(3,r+1):
        j0=cm//k
        al,ah=caps[k-1]
        ll,hh=lc[:j0+1],hc[:j0+1]
        for i in range(j0,cm//2):
            l=min(cm//2,cm*i//(cm-i));h=min(cm//2,up(cm*(i+1),cm-i-1))
            ll.append(ll[-1]+(al[l]*pc[cm-i][0])//((i+1)*Q))
            hh.append(hh[-1]+up(ah[h]*pc[cm-i-1][1],i*Q))
        caps[k]=ll,hh
    return caps

def exact_ranks(cm,r):
    xp=[power(F(j,cm),2,5) for j in range(cm//2+1)]
    power3=[(0,0)]+[power(F(i,cm),-3,5) for i in range(1,cm+1)]
    v1,w1=[0]*(cm+1),[0]*(cm+1)
    for j in range(cm//2,cm):
        u=cm-j
        mlo=max(0,5*(xp[u][0]-xp[u-1][1])//2)
        mhi=up(5*(xp[u][1]-xp[u-1][0]),2)
        v1[j+1]=v1[j]+mlo*cm//(j+1)
        w1[j+1]=w1[j]+up(mhi*cm,j)
    caps={1:(v1,w1)}
    for k in range(2,r+1):
        j0=cm//(k+1)
        la,ha=caps[k-1]
        end=len(la)-1
        lo,hi=[0]*(j0+1),[0]*(j0+1)
        for j in range(j0,cm//2):
            l=min(end,cm*j//(cm-j));h=min(end,up(cm*(j+1),cm-j-1))
            lo.append(lo[-1]+la[l]*power3[cm-j][0]//((j+1)*Q))
            hi.append(hi[-1]+up(ha[h]*power3[cm-j-1][1],j*Q))
        caps[k]=lo,hi
    return caps

def mass_exact(hi,i,j):
    return hi[j]-hi[i]

def mass_cap(lo,hi,i,j,j0):
    if i>=j0:
        return hi[j]-hi[i]
    if j<=j0:
        return hi[j]-lo[i]
    return hi[j]-lo[i]

def H_row(r,cap):
    f=[];total=F();k=1
    while total<1:
        cum=min(F(1),total+cap)
        if k<r:
            cum=min(cum,(1+total)/2)
        f.append(cum-total);total=cum;k+=1
    return prod(1/(1+k**k*prod(s)) for k in range(1,r) for s in combinations(f,k))

def prep_tail(m,t,cm,hg,fg,last,mesh,K,path):
    c=F(3,5)
    v,w=interval(c,mesh,9,omega_cells(mesh,9),euler_box())
    lc,hc=lt.cap_enclosure(c,cm,Box(v/(1+v),w/(1+w)),Box(*prime_moment(c)))
    caps=rank_caps(cm,lc,hc,last)
    exact=exact_ranks(cm,last-1)
    pt=[0]+[power(F(j,m),-3,5)[0] for j in range(1,m+1)]
    data=[m,t,cm,hg,fg,last-4,K,*pt]
    for r in range(5,last+1):
        cap=lambda k: exact[k] if r<last else ([x*Q//CQ for x in caps[k][0]],[up(x*Q,CQ) for x in caps[k][1]])
        if r<last:
            hi=exact[r][1]
            mass=[mass_exact(hi,j*cm//(2*t),(j+1)*cm//(2*t)) for j in range(t)]
        else:
            l,h=caps[r]
            mass=[up(mass_cap(l,h,j*cm//(2*t),(j+1)*cm//(2*t),cm//r)*Q,CQ) for j in range(t)]
        print('rank bucket',r,'upper bin masses',[x/Q for x in mass],flush=True)
        base=[lt.ceil_fraction(Q*H_row(r,F(j+1,2*t))) for j in range(t)]
        data+=[*base,*mass,*cap(r-2)[0],*cap(r-3)[0],*(cap(r-4)[0]+[cap(r-4)[0][-1]]*(cm+1-len(cap(r-4)[0])))]
    path.write_text(' '.join(map(str,data)))

def low_rank(rank,n,m,middle,K,base, executable):
    inp,group=rank3_inputs(n,m,6,8192,K,72,3,12,8)
    inp+=' '+' '.join(map(str,base))
    out=run([executable,'2',str(rank),str(middle),'baseline'],input=inp,text=True,capture_output=True,check=True)
    print(out.stderr.replace('rank3 mass',f'rank{rank} mass'),end='',flush=True)
    return [list(map(int,x.split())) for x in out.stdout.splitlines()],group


def build(work,steps3,steps4,output,cap):
    rank_bin=work/"rankN"
    tail_bin=work/"tail"
    for src,exe in ((HERE/"rankN.cpp",rank_bin),(HERE/"tail.cpp",tail_bin)):
        run(["g++","-O3","-std=c++20",str(src),"-o",str(exe)],check=True)
    path=work/"tail.in"
    prep_tail(720,6,cap,120,60,8,50000,7,path)
    with path.open() as f:
        out=run([tail_bin],stdin=f,capture_output=True,text=True,check=True)
    print(out.stderr,end="")
    tail=list(map(int,out.stdout.split()))
    bases={3:[110,170,240,300,400,520],4:[40,60,100,110,120,150]}
    bases={r:[z*Q//10000 for z in l] for r,l in bases.items()}
    A,g=low_rank(3,*steps3,5,bases[3],rank_bin)
    B,h=low_rank(4,*steps4,5,bases[4],rank_bin)
    assert g==h and len(A)==len(B)==len(tail)==6
    exact=exact_ranks(cap,4)
    M=[]
    for i,(a,b,t) in enumerate(zip(A,B,tail)):
        m=[mass_exact(exact[r][1],i*cap//12,(i+1)*cap//12) for r in (3,4)]
        base=sum(up(bases[r][i]*v,Q) for r,v in zip((3,4),m))
        M.append([x+y+base+t for x,y in zip(a,b)])
    obj=dict(Q=Q,composite_rows=M,column_group=g,types=6,bins=72,memory=3,
             dimer_bins=12,steps3=steps3,steps4=steps4,cap=cap)
    output.write_text(json.dumps(obj)+"\n")


if __name__=="__main__":
    ap=ArgumentParser()
    ap.add_argument("--steps3",nargs=3,type=int,default=[64,32,12])
    ap.add_argument("--steps4",nargs=3,type=int,default=[28,14,14])
    ap.add_argument("--cap",type=int,default=24000)
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    with TemporaryDirectory() as td:build(Path(td),args.steps3,args.steps4,args.output,args.cap)
