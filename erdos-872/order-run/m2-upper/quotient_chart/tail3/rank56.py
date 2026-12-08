from tail import *
import json
from argparse import ArgumentParser

BASE = {
    5:[0,0,1_000_000_000,2_000_000_000,3_000_000_000,6_000_000_000],
    6:[0,0,200_000_000,600_000_000,1_000_000_000,3_000_000_000],
    7:[0,0,50_000_000,160_000_000,650_000_000,1_300_000_000],
}
S=10**16
T=S//Q

def power_s(x,p,q):
    if not x:return 0,0
    if p<0:x,p=1/x,-p
    h=int(S*ceil_power(x,p,q,S))
    return h-1,h


def chart_inputs(n,m,K,lo,hi,coarse=False):
    z,group=rank3_inputs(n,m,6,8192,K,72,3,12,8)
    z=z.split()
    assert int(z[4])==20
    np=8192
    a=[power_s(F(i,np),-3,5) for i in range(np+1)]
    x=[power_s(F(i,n),7,5) for i in range(n+1)]
    xx=[(max(0,5*(e[0]-s[1])//7),up(5*(e[1]-s[0]),7)) for s,e in zip(x,x[1:])]
    vp=[(power_s(F(3*n+i+1,n),-7,5)[0],power_s(F(3*n+i,n),-7,5)[1]) for i in range(n)]
    z=z[:8]+[str(g) for h in a+xx+vp for g in h]+z[-60:]
    if coarse:
        bs=[(0,12),(0,6),(10,12),(7,10),(6,7)]
        ps=[(F(D*lo,12).__floor__(),F(D*hi,12).__ceil__(),0) for lo,hi in bs]
        z[4]=str(len(ps))
        return ' '.join(z[:-60]+[str(g) for p in ps for g in p]),group
    if hi<0:
        z[4]='1'
        return ' '.join(z[:-60]+['0',str(D),'0']), [0]*len(group)
    z[4]=str(hi-lo)
    return ' '.join(z[:-60]+z[len(z)-60+3*lo:len(z)-60+3*hi]),group

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('rank',type=int,choices=(5,6,7))
    ap.add_argument('--n',type=int,default=12)
    ap.add_argument('--m',type=int,default=10)
    ap.add_argument('--mid',type=int,default=5)
    ap.add_argument('--inner',type=int,default=5)
    ap.add_argument('--preouter',type=int,default=5)
    ap.add_argument('--after_inner',type=int,default=5)
    ap.add_argument('--cap',type=int,default=24000)
    ap.add_argument('--K',type=int)
    ap.add_argument('--mode',type=int,default=3)
    ap.add_argument('--profile',type=int,nargs=2,default=[0,-1])
    ap.add_argument('--coarse',action='store_true')
    ap.add_argument('--base',type=int,nargs=6)
    ap.add_argument('--single-base',action='store_true')
    a=ap.parse_args()
    bas=a.base or BASE[a.rank]
    z,group=chart_inputs(a.n,a.m,a.K or a.rank,*a.profile,coarse=a.coarse)
    mul=[F(1)] if a.single_base else [F(0),F(1,16),F(1,8),F(1,4),F(1,2),F(3,4),F(1),F(3,2)]
    nb=len(mul)
    bas=[[int(u*b*T) for u in mul] for b in bas]
    z+=' '+' '.join(map(str,[nb,*[b for row in bas for b in row]]))
    if a.mode==4:
        z+=' '+' '.join(str(j) for i in range(8193) for j in power_s(F(i,8192),2,5))
    proc=run([P/'rank56',str(a.mode),str(a.rank),str(a.mid),'baseline',str(a.inner),str(a.after_inner),str(a.preouter)],input=z,text=True,capture_output=True,check=True)
    print(proc.stderr,end='')
    d=[list(map(int,u.split())) for u in proc.stdout.splitlines()]
    bound=exact_ranks(a.cap,a.rank)[a.rank][1]
    h=[[up(b*mass_exact(bound,i*a.cap//12,(i+1)*a.cap//12),Q) for b in bas[i]] for i in range(6)]
    out=[[up(min(q+s for q,s in zip(refs,row[j:j+nb])),T) for j in range(0,len(row),nb)] for refs,row in zip(h,d)]
    print('rows',out)
    print('sums',list(map(sum,zip(*out))))
