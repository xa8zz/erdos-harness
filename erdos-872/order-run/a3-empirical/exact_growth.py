"""Normalize true minimax, keeping gaps in the solved board sizes explicit."""

import csv
import math
import pathlib
import sys

from analyze import fit


def write(path,rows):
    with open(path,"w")as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
        w.writeheader();w.writerows(rows)


def run(src,out):
    rs=list(csv.DictReader(open(src)))
    rows=[]
    for r in rs:
        n,p,s=map(int,(r["n"],r["L_P"],r["L_S"]))
        pi=sum(all(j%d for d in range(2,math.isqrt(j)+1))for j in range(2,n+1))
        rows.append(dict(n=n,L_P=p,L_S=s,gap=p-s,pi=pi,P_excess=p-pi,S_excess=s-pi,
                         P_over_n_by_log=p*math.log(n)/n,S_over_n_by_log=s*math.log(n)/n,
                         P_over_pi=p/pi,S_over_pi=s/pi))
    write(out/"exact_growth.csv",rows)
    fits=[]
    for lo in (20,60,100):
        pts=[r for r in rows if lo<=r["n"]<=180]
        assert len(pts)==181-lo
        for turn in ("P","S"):
            z,a=fit([math.log(math.log(r["n"])) for r in pts],
                    [math.log(r["L_"+turn]/r["n"]) for r in pts])
            fits.append(dict(first=turn,from_n=lo,to_n=180,points=len(pts),alpha=z,constant=a))
    write(out/"exact_finite_fits.csv",fits)


if __name__=="__main__":
    run(pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path("."))
