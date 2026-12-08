from functools import cache
from fractions import Fraction as F
from random import Random
from means import Mean,bits


def raw(g):
    @cache
    def val(parts,s):
        if not parts:return 0
        best=[]
        for j,m in enumerate(parts):
            if j and m==parts[j-1]:continue
            for i in bits(m):
                b=1<<i
                if (g.down[i] if s else g.up[i])&m!=b:continue
                gone=m&(g.up[i] if s else g.down[i])
                nex=m^gone
                nxt=tuple(sorted(parts[:j]+parts[j+1:]+((nex,) if nex else ())))
                best.append((0 if s else g.weight(gone))+val(nxt,not s))
        return (min if s else max)(best)
    return val


def run():
    rng=Random(872);checks=duals=exact=0
    for q in range(1,9):
        g=Mean(q)
        for weighted in range(2):
            if weighted:g.core_weight=rng.randrange(1<<q)
            g.get.cache_clear();val=raw(g)
            dual=Mean(q);dual.down,dual.up=g.up,g.down
            dual.core_weight=g.core_weight
            for m in range(1,1<<q):
                l,r,t,v=g.get(m);dual_v=dual.get(m)[3]
                assert v+dual_v==g.weight(m)
                assert l[0][1]==val((m,),False) and r[0][1]==val((m,),True)
                duals+=1
                if any(g.down[i]&~m for i in bits(m)):continue
                assert r[0][1]==0 and t==v and v<=l[0][1]<=2*v
                for k in range(1,5 if q>=7 else 7):
                    P,S=val((m,)*k,False),val((m,)*k,True)
                    assert k*v-t<=S<=k*v<=P<=k*v+t
                    checks+=1;exact+=S==P
            for _ in range(20):
                masks=tuple(sorted(rng.randrange(1,1<<q) for j in range(3)))
                cur=[g.get(m)for m in masks]
                v=sum(z[3]for z in cur);t=max(z[2]for z in cur)
                assert v-t<=val(masks,True)<=v<=val(masks,False)<=v+t
                checks+=1
            dual.get.cache_clear()
    g=Mean(3)
    assert g.get(7)[3]==F(5,4)
    print("explicit sum/mean bounds",checks,"equal-start intervals directly forcing the mean",exact,
          "poset/dual complements and standalone exact starts",duals)


if __name__=="__main__":run()
