from fractions import Fraction as F
from itertools import combinations,product
from random import Random
from math import comb,prod


def subsets(s):
    return [z for r in range(1,len(s)+1)for z in combinations(s,r)]


def check():
    rng=Random(872404);steps=tests=0
    for d in range(2,6):
        types=subsets(tuple(range(d)))
        for _ in range(8):
            ns=[rng.randrange(2,5)for _ in range(d)]
            theta={s:F(k,k+1)for s in types if(k:=rng.randrange(1,8))}
            wt={s:F(rng.randrange(11),rng.randrange(1,8))for s in types}
            targets=[(s,tuple(zip(s,ids)),wt[s])for s in types for ids in product(*(range(ns[i])for i in s))]
            W=sum(v for _,_,v in targets);unused=set(types)
            formula=sum(wt[s]*prod(ns[i]for i in s)*prod(theta[t]for t in subsets(s))for s in types)
            def pot():
                return sum(v*prod(theta[t]for t in subsets(s)if t in unused)for s,ids,v in targets)
            assert pot()==formula
            for S in sorted(types,key=lambda a:(len(a),a)):
                prior=pot();unused.remove(S);w={};unaffected=F()
                for s,ids,v in targets:
                    rem=v*prod(theta[t]for t in subsets(s)if t in unused)
                    if set(S)<=set(s):
                        x=tuple((i,k)for i,k in ids if i in S)
                        w[x]=w.get(x,F())+rem
                    else:unaffected+=rem
                assert unaffected+theta[S]*sum(w.values())==prior
                assert all(v<=W/prod(ns[i]for i in S)for v in w.values())
                down={x for x in w if rng.randrange(2)}
                targets=[(s,ids,v)for s,ids,v in targets if not set(S)<=set(s) or tuple((i,k)for i,k in ids if i in S)in down]
                assert pot()==unaffected+sum(w[x]for x in down)
                assert pot()-prior==sum(w[x]for x in down)-theta[S]*sum(w.values())
                steps+=1
            assert pot()==sum(v for _,_,v in targets)
            tests+=1
    print("overlapping labelled-payoff systems",tests,"independent completion-weight and telescope stages",steps)


if __name__=="__main__":check()
