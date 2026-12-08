import csv
from itertools import product
import math
import subprocess
import sys
from collect import HDR


def screens(side):
    if side=="S":
        ref=["burnsq","p-t-u-2-0-0.1","p-u0-u-2-1-0.03"]
        plans=set()
        for scope in "tma":
            for price in ["0","1","2","neg1"]:
                for flags in ["p0.25","p0.65","p1.5","p2","p4","p10","q0.5","q2","q4","pr","pr~p2","pr~q2","hi"]:
                    plans.add(f"w-{scope}-{price}-2-0-0~{flags}")
            for slope in ["neg1","neg0.5","0.5","1"]:
                for boost in ["p1","p2","q2"]:
                    plans.add(f"w-{scope}-1-2-0-{slope}~{boost}")
        return ref,sorted(plans)
    plans=set()
    for scope,exp,shape,w in product(["t","u0","u3"],[1,2,3],["flat","pp","ord","dist"],[0,.03,.1,.25,.55]):
        plans.add(f"p-{scope}-u-{exp}-1-{w}~{shape}")
    return sorted(plans),["topkill","prime","w-a-1-4-0-0"]


if __name__=="__main__":
    side,exe,n,start,*rest=sys.argv[1:]
    ps,ss=screens(side)
    if rest:
        a,b=map(int,rest[:2])
        if side=="P":ps=ps[a:b]
        else:ss=ss[a:b]
    print(HDR,flush=True)
    subprocess.run([exe,n,",".join(ps),",".join(ss),start],check=True)
