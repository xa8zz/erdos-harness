"""Enumerate each optimal P/S opening pair, not only the smallest-optimum variation."""

import argparse
import csv
import io
import pathlib
import subprocess
import tempfile


def branches(binary,exact,known,ns,out):
    rows=[]
    ref=list(csv.DictReader(known.open()))
    for n in ns:
        p=[r for r in ref if int(r["n"])==n and r["starter"]=="P"]
        s=[r for r in ref if int(r["n"])==n and r["starter"]=="S"]
        def options(seq):
            if all(int(r["chosen"])==x for r,x in zip(p,seq)):
                return list(map(int,p[len(seq)]["all_optimal"].split()))
            prefix=[dict(p[i],chosen=str(x)) for i,x in enumerate(seq)]
            with tempfile.NamedTemporaryFile(mode="w") as pf:
                w=csv.DictWriter(pf,p[0].keys(),lineterminator="\n")
                w.writeheader();w.writerows(prefix+s);pf.flush()
                text=subprocess.check_output([binary,str(n),str(n),str(exact),"20",str(len(seq)+1),"1",pf.name],text=True)
            result=next(csv.DictReader(io.StringIO(text)))
            assert result["starter"]=="P" and int(result["ply"])==len(seq)+1
            return list(map(int,result["all_optimal"].split()))
        for a in options([]):
            for b in options([a]):
                rs=options([a,b])
                rows.append(dict(n=n,P_first=a,S_reply=b,all_next_optimal_P=" ".join(map(str,rs))))
    with out.open("w")as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n");w.writeheader();w.writerows(rows)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("binary");a.add_argument("exact",type=pathlib.Path)
    a.add_argument("known",type=pathlib.Path);a.add_argument("out",type=pathlib.Path)
    a.add_argument("ns",type=int,nargs="+");o=a.parse_args()
    branches(o.binary,o.exact,o.known,o.ns,o.out)
