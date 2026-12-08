from itertools import combinations
from random import Random
from math import prod
from fractions import Fraction as Q
from collections import Counter
import time,sys
from search import cap,greedy

def rank_mod(rows,p=1009):
 piv={}
 for row in rows:
  row=[x%p for x in row]
  for i,x in enumerate(row):
   if not x:continue
   if i in piv:
    r=piv[i];row=[(a-x*b)%p for a,b in zip(row,r)]
   else:
    q=pow(x,-1,p);piv[i]=[a*q%p for a in row];break
 return len(piv)

def liftable(m,cols):
 rows=[[int(c>>i&1) for c in cols] for i in range(m)]
 if rank_mod(rows)!=m:return False
 return all(rank_mod([[int(c>>i&1) for c in cols if not c>>j&1] for i in range(m)])==m-1 for j in range(m))

def orbit(pat,m):
 mask=(1<<m)-1
 return sorted({((pat<<i)|(pat>>(m-i)))&mask for i in range(m)})

def regular_instance(rng):
 m=rng.choice([5,7,8,9]);k=rng.choice([2,3,4,5])
 if k>=m-1 or m%k==0:return None
 patterns=[sum(1<<i for i in c) for c in combinations(range(m),k)]
 groups=[];used=set()
 rng.shuffle(patterns)
 for pat in patterns:
  if pat in used:continue
  orb=orbit(pat,m);used.update(orb);groups.append(orb)
 if len(groups)==1:return None
 groups=rng.sample(groups,rng.randint(2,min(5,len(groups))))
 cols=tuple(c for g in groups for c in g)
 if not liftable(m,cols):return None
 costs=[rng.choice([1,2,3,5,7,11,17,23]) for g in groups for _ in [0] for c in g]
 # above emits independently for each c, replace with orbit constants
 costs=[w for g in groups for w in [rng.randint(1,20)] for c in g]
 supports=[tuple(i for i,c in enumerate(cols) if c>>j&1) for j in range(m)]
 assert len({sum(costs[i] for i in E) for E in supports})==1
 return cols,supports,costs

def graph_instance(rng):
 m=rng.choice([5,7,9]);edges=list(combinations(range(m),2));cols=tuple((1<<a)|(1<<b) for a,b in edges)
 costs=[rng.randint(5,20)]*len(edges); idx={e:i for i,e in enumerate(edges)}
 for _ in range(rng.randint(5,30)):
  a,b,c,d=rng.sample(range(m),4);delta=rng.randint(-6,6)
  changes=[(idx[tuple(sorted(e))],sign*delta) for e,sign in [((a,b),1),((b,c),-1),((c,d),1),((d,a),-1)]]
  if all(costs[i]+v>0 for i,v in changes):
   for i,v in changes:costs[i]+=v
 supports=[tuple(i for i,col in enumerate(cols) if col>>j&1) for j in range(m)]
 assert len({sum(costs[i] for i in E) for E in supports})==1
 return cols,supports,costs

def fast_lower(ws,ks,C):
 a=greedy(ws,ks,C)
 # proportional integer allocation if minimum-one constraints fit
 n=[max(1,C//(len(ws)*w)) for w in ws]
 if sum(w*x for w,x in zip(ws,n))<=C:
  a=max(a,greedy(ws,n,C))
 return a

def evaluate(costs,supports,counts):
 C=sum(a*b for a,b in zip(costs,counts));rows=[];upper=Q(0)
 for E in supports:
  ws=tuple(costs[i] for i in E);ks=tuple(counts[i] for i in E);num=prod(ks)
  if not num:continue
  upper+=Q(num,fast_lower(ws,ks,C));rows.append((tuple(sorted(ws,reverse=True)),num))
 return C,rows,upper

def run(seed,seconds):
 rng=Random(seed);start=time.monotonic();tries=exact=instances=0;best=Q(0)
 while time.monotonic()-start<seconds:
  shape=graph_instance(rng) if rng.randrange(2)==0 else regular_instance(rng)
  if not shape:continue
  cols,supports,costs=shape;instances+=1
  for _ in range(12):
   typ=rng.randrange(5)
   if typ==0:counts=[1]*len(cols)
   elif typ==1:counts=[rng.randint(1,7) for _ in cols]
   elif typ==2:counts=[rng.choice([1,1,2,3,5,10,20]) for _ in cols]
   else:
    E=rng.choice(supports);counts=[1]*len(cols)
    for i in E:counts[i]=rng.randint(2,30) if typ==3 else max(1,400//costs[i])
   C,rows,bound=evaluate(costs,supports,counts);tries+=1
   if bound>best:
    best=bound;print('best upper',float(best),best,'family',cols,'costs',costs,'counts',counts,'budget',C,'tries',tries,flush=True)
   if bound>1:
    exact+=1
    v=sum((Q(num,cap(ws,C)) for ws,num in rows),Q(0))
    print('exact',v,cols,costs,counts,C,flush=True)
    if v>1:return
  if tries%12000<12:print('progress',seed,tries,instances,exact,float(best),flush=True)
 print('done',seed,tries,instances,exact,best,flush=True)
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]))
