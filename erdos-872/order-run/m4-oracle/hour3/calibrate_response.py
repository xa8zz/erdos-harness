from pathlib import Path
from collections import defaultdict
from functools import cache
from math import isqrt
import csv
import subprocess
import sys


def merge(inputs,out):
    data=defaultdict(dict)
    for p in inputs:
        for r in csv.DictReader(Path(p).open()):
            n,b,m=int(r["n"]),int(r["B"]),int(r["mode"])
            val=int(r["P"]),int(r["S"])
            assert m not in data[n,b] or data[n,b][m]==val
            data[n,b][m]=val
    ex=Path(__file__).with_name("squarefree-exact")/"exact.csv"
    ext={(int(r["n"]),int(r["B"])):(int(r["E_P"]),int(r["E_S"]))for r in csv.DictReader(ex.open())}
    w=csv.writer(out,lineterminator="\n")
    w.writerow(["n","B","starter","block_worst","joint","weighted_worst","coupon_worst","free_minimax"])
    for k,rows in sorted(data.items(),key=lambda z:(z[0][1],z[0][0])):
        if len(rows)!=4:continue
        for side,st in enumerate("PS"):
            l,u,j,c=(rows[m][side]for m in range(4))
            assert l<=j<=u
            e=ext[k][side]if k in ext else None
            assert e is None or l<=e<=min(u,c)
            w.writerow([*k,st,l,j,u,c,e])


def grid(kind):
    if kind=="dense":
        for b,l,h,s in [(0,20,130,1),(2,80,250,1),(3,160,420,2),(5,260,720,3),(7,500,1100,5),(11,700,1800,11)]:
            for n in range(l,h+1,s):print(n,b)
    else:
        assert kind=="sparse"
        for b,ns in [(0,[*range(10,91,5),78,99,105]),(2,[*range(50,181,10),105,195,210,239]),
                     (3,[100,130,150,200,250,300,350]),(5,[100,200,300,400,500]),
                     (7,[100,300,500,700]),(11,[500,700,900,1100])]:
            for n in sorted(set(ns)):print(n,b)


def raw(n,B,side,mode):
    A=frozenset(x for x in range(2,n+1)if all(x%p for p in range(2,B+1)) and all(x%(d*d)for d in range(2,isqrt(x)+1)))
    ds={x:frozenset(d for d in A if x%d==0)for x in A};us={x:frozenset(d for d in A if d%x==0)for x in A}
    rank={x:sum(1 for p in ds[x]if len(ds[p])==1)for x in A}
    @cache
    def f(m,s):
        if not m:return 0
        if not s:
            opts=[x for x in m if len(us[x]&m)==1]
            if mode in (0,2):
                def pri(x):
                    d=ds[x]&m
                    return 32*len(d)+sum(((len(us[y]&m)-1)**2)>>(rank[y]-1)for y in d-{x}),x
                opts=[max(opts,key=pri)]
            return max(len(ds[x]&m)+f(m-ds[x],1)for x in opts)
        opts=[x for x in m if len(ds[x]&m)==1]
        if mode in (1,2):
            def pri(x):
                return sum((65536+len(ds[y]&m)//2)//len(ds[y]&m)for y in us[x]&m),-x
            opts=[max(opts,key=pri)]
        if mode==3:
            def pri(x):
                if len(us[x]&m)==1:return 0,-x
                return ((1<<60)+(int(rank[x]==1)<<59)+sum((65536+(2**rank[y]-1)//2)//(2**rank[y]-1) for y in us[x]-{x})),-x
            opts=[max(opts,key=pri)]
        return min(f(m-us[x],0)for x in opts)
    return f(A,side)


def check(file,exe):
    rows=list(csv.DictReader(Path(file).open()))
    cnt=0
    for r in rows:
        n,b,st=int(r["n"]),int(r["B"]),r["starter"]
        num=list(map(int,(r["block_worst"],r["weighted_worst"],r["joint"],r["coupon_worst"])))
        if n<=35 and (n+b)%4==0:
            assert [raw(n,b,st=="S",m) for m in range(4)]==num;cnt+=4
        v=subprocess.run([exe,str(n),str(b),st,"block","weighted"],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,check=True)
        j,=[l for l in v.stdout.splitlines()if l.startswith("M,")]
        assert int(j.split(",")[7])==num[2],(r,j)
    equal=sum(r["block_worst"]==r["weighted_worst"]for r in rows)
    better=sum(int(r["weighted_worst"])<int(r["coupon_worst"])for r in rows)
    worse=sum(int(r["weighted_worst"])>int(r["coupon_worst"])for r in rows)
    exact=[r for r in rows if r["free_minimax"]]
    print(len(rows),"full best-response brackets,",equal,"pin exact values; weighted-vs-coupon better/worse",better,worse)
    print(len(exact),"comparisons to full exact grid;",sum(r["joint"]!=r["free_minimax"]for r in exact),"joint scores differ;",cnt,"raw labelled value tests,",len(rows),"independent original-policy replays")


if __name__=="__main__":
    if sys.argv[1]=="grid":grid(sys.argv[2])
    elif sys.argv[1]=="merge":merge(sys.argv[2:],sys.stdout)
    else:check(sys.argv[2],sys.argv[3])
