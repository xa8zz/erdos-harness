"""Serial policy improvement by exact terminal rollouts of finite opening deviations."""
from concurrent.futures import ThreadPoolExecutor
import csv
from math import isqrt
from pathlib import Path
import subprocess
import sys


def run(exe,n,p,s,pref,trace):
    command=[exe,str(n),p,s,"P",":".join(map(str,pref)) or "none"]
    if trace:command.append("trace")
    r=subprocess.run(command,capture_output=True,text=True,check=True)
    path=[int(line.split()[1]) for line in r.stderr.splitlines()] if trace else []
    return int(r.stdout.split(",")[5]),path


def candidates(n,moves,width):
    live=bytearray([1])*(n+1);live[0]=live[1]=0
    for x in moves:
        live[x::x]=bytes(n//x)
        for d in range(2,isqrt(x)+1):
            if x%d==0:live[d]=live[x//d]=0
    L=[]
    for d in range(2,min(10000,n//2)+1):
        if live[d]:
            total=sum(live[2*d::d])
            top=sum(live[(n//(2*d)+1)*d::d])
            if total:L.append((d,top,total))
    bytop=sorted(L,key=lambda x:(-x[1],x[0]))
    byall=sorted(L,key=lambda x:(-x[2],x[0]))
    return list(dict.fromkeys(a[0] for rank in (bytop,byall) for a in rank[:width]))


if __name__=="__main__":
    exe,n,p,s,ks,threads,width,*history=sys.argv[1:]
    pref=[]
    if history:
        with open(history[0]) as f:
            for row in csv.DictReader(f):
                if row["accepted"]=="1":pref=list(map(int,row["exact_prefix"].split(":")))
    n=int(n);length,path=run(exe,n,p,s,pref,True)
    print("n,P,S,S_turn,reply,incumbent,candidate_length,accepted,exact_prefix",flush=True)
    for turn in map(int,ks.split(",")):
        i=2*turn-1
        prefix=path[:i];options=[q for q in candidates(n,prefix,int(width)) if q!=path[i]]
        with ThreadPoolExecutor(max_workers=int(threads)) as pool:
            vals=list(pool.map(lambda q:run(exe,n,p,s,prefix+[q],False)[0],options))
        best=min([length]+vals)
        original=length
        take=None if best==length else options[vals.index(best)]
        for q,v in zip(options,vals):
            print(f"{n},{p},{s},{turn},{q},{original},{v},{int(q==take)},"+
                  (":".join(map(str,prefix+[q])) if q==take else ""),flush=True)
        if take is not None:
            length,path=run(exe,n,p,s,prefix+[take],True)
            assert length==best
