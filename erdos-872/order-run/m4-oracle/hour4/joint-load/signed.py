from random import Random
from fractions import Fraction as Q
from math import prod
from time import monotonic
from search import partitions,cap
from noncover import fast_lower

def gen(rng):
 u=rng.randrange(4,10);costs=[rng.randint(-20,40) for _ in range(u)]
 if min(costs)>=0 or sum(costs)<=0:return
 candidates=[s for s in range(1,1<<u) if sum(costs[i] for i in range(u) if s>>i&1)>0]
 # draw positive-block partitions from dense candidates, then retain a small union
 allcovers=partitions(candidates,u)
 if len(allcovers)<3:return
 allcovers=rng.sample(allcovers,min(len(allcovers),rng.randint(3,8)))
 blocks=sorted({candidates[i] for e in allcovers for i in e});edges=partitions(blocks,u)
 if len(edges)<3:return
 w=[sum(costs[i] for i in range(u) if s>>i&1) for s in blocks]
 return costs,blocks,edges,w

def main(seconds):
 rng=Random(1234);start=monotonic();tries=exact=0;best=Q(0)
 while monotonic()-start<seconds:
  g=gen(rng)
  if not g:continue
  atom,blocks,edges,w=g
  for _ in range(12):
   typ=rng.randrange(4)
   if typ==0:k=[1]*len(w)
   elif typ==1:k=[rng.randint(1,6) for _ in w]
   else:
    E=rng.choice(edges);k=[1]*len(w)
    for i in E:k[i]=rng.randint(2,40) if typ==2 else max(1,150//w[i])
   C=sum(a*b for a,b in zip(w,k));rows=[];up=Q(0)
   for e in edges:
    ws=tuple(w[i] for i in e);ks=tuple(k[i] for i in e);num=prod(ks)
    up+=Q(num,fast_lower(ws,ks,C));rows.append((tuple(sorted(ws,reverse=True)),num))
   tries+=1
   if up>best:best=up;print('best',float(best),best,'atoms',atom,'blocks',blocks,'weights',w,'counts',k,'tries',tries,flush=True)
   if up>1:
    exact+=1;v=sum((Q(num,cap(ws,C)) for ws,num in rows),Q(0))
    print('exact',v,atom,blocks,w,k,C,flush=True)
    if v>1:return
 print('done',tries,exact,best,flush=True)
if __name__=='__main__':main(150)
