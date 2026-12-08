"""Combine profile batches; verify legal, value-preserving prefixes and terminal lines."""

import argparse
import csv
import itertools
import pathlib


def write(path,rows):
    with path.open("w")as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
        w.writeheader();w.writerows(rows)


def combine(files,exact,out):
    sizes={int(x["n"]):(int(x["L_P"]),int(x["L_S"])) for x in csv.DictReader(exact.open())}
    by={}
    for file in files:
        for r in csv.DictReader(file.open()):
            assert all(v is not None for v in r.values()),file
            key=int(r["n"]),r["starter"],int(r["ply"])
            assert key not in by or by[key]==r,(key,by.get(key),r)
            by[key]=r
    prefixes,lines=[],[]
    for (n,start),iters in itertools.groupby(sorted(by),lambda key:key[:2]):
        live=set(range(2,n+1));L=sizes[n][start=="S"]
        path=[]
        for i,key in enumerate(iters):
            r=by[key];x=int(r["chosen"])
            opts=list(map(int,r["all_optimal"].split()))
            assert int(r["ply"])==i+1 and int(r["value"])==L-i
            assert r["actor"]==("S" if (start=="S")^(i%2) else "P")
            assert x==min(opts) and set(opts)<=live
            if r["actor"]=="P":assert (int(r["burnsq"]) in opts)==(int(r["burnsq_regret"])==0)
            live={z for z in live if z%x and x%z}
            path.append(r)
        if len(path)>=4:prefixes.extend(path[:4])
        if len(path)==L:
            assert not live
            lines.extend(path)
    starts=[by[k] for k in sorted(by) if k[2]==1]
    write(out/"optimal_starts.csv",starts)
    write(out/"optimal_prefixes.csv",prefixes)
    if lines:write(out/"optimal_lines.csv",lines)
    return prefixes,lines


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("exact",type=pathlib.Path)
    parser.add_argument("out",type=pathlib.Path)
    parser.add_argument("files",type=pathlib.Path,nargs="+")
    args=parser.parse_args()
    p,l=combine(args.files,args.exact,args.out)
    print(f"{len(p)} opening-prefix rows; {len(l)} rows in complete optimal lines")
