from random import Random
from fractions import Fraction as Q
from math import prod
from search import trial,cap
r=Random(872);checked=cases=exact=0;mx=Q(0)
for _ in range(10000):
 u=r.randrange(3,10);data=trial(r,u)
 if data is None:continue
 blocks,edges,potentials,costs=data
 k=[r.randint(1,10) for _ in blocks];C=sum(a*b for a,b in zip(costs,k))
 d=[sum(k[i] for i,A in enumerate(blocks) if A>>x&1) for x in range(u)]
 n=[min(d[x] for x in range(u) if A>>x&1) for A in blocks]
 assert all(b>=a for a,b in zip(k,n))
 val=Q(0)
 for e in edges:
  assert sum(n[i]*costs[i] for i in e)<=C
  val+=Q(prod(k[i] for i in e),prod(n[i] for i in e));cases+=1
 assert val<=1,(blocks,edges,k,d,n,val)
 mx=max(mx,val);checked+=1
 # independently compute full integer box opt for a small selected subset of cases
 if C<=120 and len(edges)<=12:
  actual=sum((Q(prod(k[i] for i in e),cap(tuple(sorted((costs[i] for i in e),reverse=True)),C)) for e in edges),Q(0))
  assert actual<=val;exact+=1
print('exact-cover certificate held',checked,'families',cases,'supports, max bound',mx,'full box recomputations',exact)
