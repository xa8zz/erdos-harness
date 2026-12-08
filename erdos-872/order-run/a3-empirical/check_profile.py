"""Check profile values, entire optimal option sets and reported regret without pruning."""

import csv
import functools
import io
import pathlib
import subprocess
import sys

from check_exact import reference


def test(binary):
    exact=pathlib.Path(__file__).with_name("exact.csv")
    run=subprocess.check_output([binary,"2","30",str(exact),"16","9"],text=True)
    rows=list(csv.DictReader(io.StringIO(run)))
    for n in range(2,31):
        xs=range(2,n+1)
        masks=[sum(1<<i for i,y in enumerate(xs) if x%y==0 or y%x==0) for x in xs]
        val=reference(masks)
        for starter in ("P","S"):
            m=(1<<(n-1))-1
            for row in (r for r in rows if int(r["n"])==n and r["starter"]==starter):
                s=row["actor"]=="S";k=val(m,0,s)
                vs={x:1+val(m&~masks[x-2],0,not s) for x in xs if m>>(x-2)&1}
                opts=sorted(x for x,v in vs.items() if v==k)
                assert k==int(row["value"]) and opts==list(map(int,row["all_optimal"].split()))
                x=int(row["chosen"])
                assert x==opts[0]
                if not s:
                    bx=int(row["burnsq"])
                    assert k-vs[bx]==int(row["burnsq_regret"])
                m&=~masks[x-2]
    print(f"{len(rows)} exact profile rows (both starts, n<=30, up to 9 plies) match unpruned recursion")


def restricted(binary):
    for n in range(2,28):
        xs=range(2,n+1)
        conf={x:sum(1<<(y-2) for y in xs if x%y==0 or y%x==0)for x in xs}
        val=reference(list(conf.values()))
        @functools.cache
        def rec(mask,s,left):
            if not mask:return 0
            if not left:return val(mask,0,s)
            legal=[x for x in xs if mask>>(x-2)&1]
            if s:return 1+min(rec(mask&~conf[x],False,left)for x in legal)
            up={d:sum(y!=d and y%d==0 for y in legal) for d in legal}
            score=lambda x:sum(v*v for d,v in up.items() if d<x and x%d==0)
            U=[x for x in legal if 2*x>n]
            if U and max(map(score,U)):
                move=max(U,key=lambda x:(score(x),x))
            else:
                degree={x:(mask&conf[x]).bit_count()-1 for x in legal}
                live=[x for x in legal if degree[x]>0]
                move=min(live,key=lambda x:(degree[x],-x)) if live else max(legal)
            return 1+rec(mask&~conf[move],True,left-1)
        full=(1<<(n-1))-1
        text=subprocess.check_output([binary,str(n),str(val(full,0,False)),"3","15"],text=True)
        for r in csv.DictReader(io.StringIO(text)):
            k=int(r["fixed_P_opening_moves"])
            assert rec(full,False,k)==int(r["length_against_optimal_S"])
    print("78 restricted minimax values match independent unpruned recursion")


if __name__=="__main__":
    test(sys.argv[1])
    if len(sys.argv)>2:restricted(sys.argv[2])
