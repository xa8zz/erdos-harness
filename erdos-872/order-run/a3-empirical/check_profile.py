"""Check profile values, entire optimal option sets and reported regret without pruning."""

import csv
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


if __name__=="__main__":
    test(sys.argv[1])
