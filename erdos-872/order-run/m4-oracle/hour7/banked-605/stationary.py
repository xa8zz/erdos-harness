from fractions import Fraction as F
from functools import lru_cache
from sys import argv

S=10**17; Q=10**9; MASS=10**16
def floors(x):return x.numerator//x.denominator
def atanhlo(x):
    a=x.numerator;b=x.denominator;p=a;r=b;total=0
    for j in range(1,69,2):
        total+=2*S*p//(r*j)
        p*=a*a;r*=b*b
    return total
log2=atanhlo(F(1,3))
@lru_cache(None)
def interval_log_int(n):
    assert n>0
    k=n.bit_length()-1; b=1<<k
    r=atanhlo(F(n-b,n+b))
    return r+k*log2, r+35+k*(log2+35)

with open(argv[1]) as fp: h=tuple(map(int,fp.readline().split()));K=[list(map(int,s.split())) for s in fp]
assert h in [(8,0,128,32,4,2),(8,0,128,32,4,2,8,2,2)] and len(K)==32
with open(argv[2]) as fp:mass=list(map(int,fp.readline().split()));op=[list(map(int,s.split())) for s in fp]
sumw=list(map(sum,K))
matrix=[[0]*32 for _ in K]; rewards=[];freq=[];tri=[]
for s,ks in enumerate(K):
    A,B,z=s//16,(s//2)%8,s%2
    costrow=op[A*2+(B>=4)]
    reward=nm=nt=0
    for c,k in enumerate(ks):
        if not k: continue
        nxt=(8+c//16 if c<128 else (c-128)//16 if c<256 else (c-256)//4)*2+(B>=4)
        matrix[nxt][s]+=k
        if 128<=c<256:nm+=k
        if c>=256:nt+=k
        reward+=k*(interval_log_int(mass[c])[0]+interval_log_int(sumw[s])[0]-interval_log_int(MASS)[1]-interval_log_int(k)[1]-interval_log_int(2)[1]-costrow[c]*(S//Q))
    matrix[s][s]-=sumw[s]
    freq.append(F(nm,sumw[s]));tri.append(F(nt,sumw[s]));rewards.append(F(reward,sumw[s]))
assert all(sum(matrix[t][s] for t in range(32))==0 for s in range(32))
matrix[-1]=sumw
matrix=[list(map(F,row))+[F(i==31)] for i,row in enumerate(matrix)]
for k in range(32):
    i=next(i for i in range(k,32) if matrix[i][k])
    matrix[k],matrix[i]=matrix[i],matrix[k]
    a=matrix[k][k]
    matrix[k]=[v/a for v in matrix[k]]
    for i,row in enumerate(matrix):
        if i!=k and row[k]:
            a=row[k]
            matrix[i]=[v-a*w for v,w in zip(row,matrix[k])]
h=[row[-1] for row in matrix]
pi=[a*b for a,b in zip(h,sumw)]
assert len(pi)==32 and min(pi)>0 and sum(pi)==1
net=sum(p*r for p,r in zip(pi,rewards))/S
pairprob=sum(p*f for p,f in zip(pi,freq))
print('stationary dimer frequency E14',floors(pairprob*10**14),floors(pairprob*10**14)+1)
if any(tri):
    trimprob=sum(p*f for p,f in zip(pi,tri))
    print('stationary trimer frequency E14',floors(trimprob*10**14),floors(trimprob*10**14)+1)
print('stationary log-surplus E14:',floors(net*10**14))
print('directed unhalved pressure >=',floors(2*(1+net)*10**14),'/ 10^14')
assert 2*(1+net)>2
