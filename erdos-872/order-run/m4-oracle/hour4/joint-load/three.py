from fractions import Fraction as Q
from random import Random
from time import monotonic
from math import prod
from search import cap
from noncover import fast_lower

E=((0,1),(0,2,3),(1,2,4))
def eval_case(costs,counts):
 C=sum(a*b for a,b in zip(costs,counts));rows=[];up=Q(0)
 for e in E:
  w=tuple(costs[i] for i in e);ks=tuple(counts[i] for i in e);p=prod(ks)
  if not p:continue
  up+=Q(p,fast_lower(w,ks,C));rows.append((tuple(sorted(w,reverse=True)),p))
 if up>1:
  ans=sum((Q(p,cap(w,C)) for w,p in rows),Q(0))
  if ans>1:
   print('COUNTEREXAMPLE',costs,counts,C,ans,[(w,p,cap(w,C)) for w,p in rows],flush=True);return ans
 return ans if up>1 else up

def main(seconds):
 rng=Random(872);start=monotonic();tries=0;best=0
 # Target the discontinuities in pair capacity first.
 for w in range(1,100):
  for a in range(1,9):
   for b in range(1,9):
    if monotonic()-start>seconds:break
    u,v=w+b,w+a
    for x in range(1,4):
     for y in range(1,4):
      for z in range(1,4):
       base=u*x+v*y+w*z
       # Candidate budget just before a pair-box product improvement.
       for q in range(2,8):
        for r in range(1,6):
         B=u*q+v*r-1;S=B-base
         if S<a+b:continue
         for A in [1,max(1,S//(2*a)),max(1,(S-b)//a)]:
          Bc=(S-a*A)//b
          if Bc<1:continue
          counts=(x,y,z,A,Bc); val=eval_case((u,v,w,a,b),counts);tries+=1
          if val>best:best=val;print('best',float(best),best,(u,v,w,a,b),counts,'tries',tries,flush=True)
          if val>1:return
       if monotonic()-start>seconds:break
      if monotonic()-start>seconds:break
     if monotonic()-start>seconds:break
    if monotonic()-start>seconds:break
   if monotonic()-start>seconds:break
  if monotonic()-start>seconds:break
 print('done',tries,best,flush=True)
if __name__=='__main__':main(260)
