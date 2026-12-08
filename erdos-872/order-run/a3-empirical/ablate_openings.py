"""Change only the first move; resume the same burn-squared policy thereafter."""

import argparse
import csv
import io
import math
import pathlib
import subprocess


def choices(n,default):
    lcm,primorial=1,1
    for k in range(2,n+1):
        if math.lcm(lcm,k)<=n:lcm=math.lcm(lcm,k)
        else:break
    for p in range(2,n+1):
        if any(p%d==0 for d in range(2,math.isqrt(p)+1)):continue
        if primorial*p>n:break
        primorial*=p
    pad=primorial
    while 2*pad<=n:pad*=2
    aliases={}
    for name,v in (("default",default),("half",default//2),("third",default//3),
                   ("quarter",default//4),("primorial",primorial),("padded-primorial",pad),
                   ("lcm-prefix",lcm),("thirty",30)):
        aliases.setdefault(v,[]).append(name)
    return aliases


def run(binary,out):
    rows=[]
    for n,default in ((10_000,5040),(100_000,55440),(1_000_000,720720)):
        for x,names in choices(n,default).items():
            ds={d for d in range(2,math.isqrt(x)+1) if x%d==0}
            ds|={x//d for d in ds}
            for s in ("divkill","topkill","prime","root","presweep_1_49"):
                text=subprocess.check_output([binary,str(n),"burnsq",s,"run",str(x)],text=True)
                r=next(csv.DictReader(io.StringIO(text)))
                rows.append(dict(n=n,opening=x,models="+".join(names),upper=int(2*x>n),
                                 initial_proper_divs=len(ds),initial_proper_multiples=n//x-1,
                                 initial_burn=sum((n//d-1)**2 for d in ds),S=s,length=int(r["length"])))
    with out.open("w")as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
        w.writeheader();w.writerows(rows)
    print(f"{len(rows)} forced-opening matches")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("binary")
    ap.add_argument("outfile",type=pathlib.Path)
    opts=ap.parse_args()
    run(opts.binary,opts.outfile)
