from functools import lru_cache
from random import Random
from math import prod
from fractions import Fraction
import time,sys

@lru_cache(maxsize=200000)
def cap(weights,C):
 if not weights:return 1
 if len(weights)==1:return C//weights[0]
 # high cost first; exact branch with continuous tail upper
 w,*tail=weights;tail=tuple(tail)
 r=len(weights); start=min((C-sum(tail))//w,max(1,C//(r*w)))
 best=start*cap(tail,C-start*w)
 stop=(C-sum(tail))//w
 for z in range(1,stop+1):
  if z==start:continue
  rem=C-z*w
  if z*rem**(r-1)<=best*(r-1)**(r-1)*prod(tail):continue
  best=max(best,z*cap(tail,rem))
 return best

def partitions(blocks,u):
 bybit=[[] for _ in range(u)]
 for i,s in enumerate(blocks):
  for j in range(u):
   if s>>j&1:bybit[j].append(i)
 def gen(m):
  if not m:
   yield ();return
  for i in bybit[(m&-m).bit_length()-1]:
   s=blocks[i]
   if m&s==s:
    yield from ((i,*tail) for tail in gen(m^s))
 return list(gen((1<<u)-1))

def greedy(weights,counts,C):
 n=list(counts); R=C-sum(a*b for a,b in zip(weights,n));
 # greedy marginal log per cost, exact lower bound independent of heuristic
 while R>=min(weights):
  i=max((i for i,w in enumerate(weights) if w<=R),key=lambda i:1/(weights[i]*n[i]))
  n[i]+=1;R-=weights[i]
 return prod(n)

def trial(rng,u):
 blocks=set(); n_parts=rng.randrange(3,12)
 for _ in range(n_parts):
  perm=rng.sample(range(u),u);n=rng.randrange(1,min(u,5)+1); cut=sorted(rng.sample(range(1,u),n-1));
  blocks.update(sum(1<<i for i in perm[a:b]) for a,b in zip([0]+cut,cut+[u]))
 blocks=sorted(blocks)
 edges=partitions(blocks,u)
 if len(edges)<3:return None
 # mixture of heavy common coordinates, uniform k, and fractional-like settings
 potentials=[rng.choice([1,1,1,2,3,5,10,20,50]) for _ in range(u)]
 costs=[sum(potentials[j] for j in range(u) if s>>j&1) for s in blocks]
 return blocks,edges,potentials,costs

def run(seed,seconds):
 rng=Random(seed); start=time.monotonic();n=exact=0;maxload=0; best=None
 while time.monotonic()-start<seconds:
  u=rng.randrange(3,10);s=trial(rng,u)
  if not s:continue
  blocks,edges,potentials,costs=s
  for _ in range(8):
   n+=1
   typ=rng.randrange(5)
   if typ==0:counts=[1]*len(blocks)
   elif typ==1:counts=[rng.randrange(1,6) for _ in blocks]
   elif typ==2:counts=[rng.choice([1,1,2,3,6,10,20]) for _ in blocks]
   else:
    E=rng.choice(edges);counts=[1]*len(blocks)
    for i in E:counts[i]=rng.randint(2,30) if typ==3 else max(1,100//costs[i])
   C=sum(a*b for a,b in zip(costs,counts))
   rows=[];total=0.;cont=0.
   for E in edges:
    ws=tuple(costs[i] for i in E);ks=tuple(counts[i] for i in E);num=prod(ks)
    r=len(E);cl=num*prod(ws)*(r/C)**r;cont+=cl
    lb=greedy(ws,ks,C);total+=num/lb;rows.append((ws,num))
    if total>1 and len(rows)>200:break
   if len(rows)!=len(edges):continue
   if total<=0.9999:
    if total>maxload:maxload=total;best=(blocks,edges,potentials,counts,C,cont,'greedy upper')
    continue
   exact+=1
   val=sum((Fraction(num,cap(tuple(sorted(ws,reverse=True)),C)) for ws,num in rows),Fraction(0))
   if float(val)>maxload:maxload=float(val);best=(blocks,edges,potentials,counts,C,cont,val);print('best',maxload,best,'n',n,'exact',exact,flush=True)
   if val>1: print('COUNTEREXAMPLE',best,flush=True);return
  if n%10000<8:print('progress',seed,n,exact,maxload,flush=True)
 print('done',seed,n,exact,maxload,best,flush=True)
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]))
