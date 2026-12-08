"""Reproduce burn-squared move statistics and independently audit telemetry on small boards."""

import argparse
import csv
import io
import math
import pathlib
import subprocess


def factors(x):
    out, p = [], 2
    while p*p<=x:
        while x%p==0:
            out.append(p)
            x//=p
        p+=1
    if x>1:out.append(x)
    return out


def trace(binary,n,s):
    job=subprocess.run([binary,str(n),"burnsq",s,"telemetry"],capture_output=True,text=True,check=True)
    row=next(csv.DictReader(io.StringIO(job.stdout)))
    return int(row["length"]),[{k:int(v) for k,v in r.items()} for r in csv.DictReader(io.StringIO(job.stderr))]


def audit(binary):
    for n in (70,125,250):
        for s in ("topkill","presweep_1_49"):
            _,rs=trace(binary,n,s)
            live=set(range(2,n+1))
            clear=lambda st,x:{v for v in st if x%v and v%x}
            safe=lambda st:{v for v in st if 2*v>n and not any(v!=z and v%z==0 for z in st)}
            for r in rs:
                if r["previous_S"]:
                    assert r["previous_S"] in live
                    live=clear(live,r["previous_S"])
                x=r["x"]
                assert x in live and len(live)==r["live"]
                ds={d for d in live if x!=d and x%d==0}
                up={d:sum(y!=d and y%d==0 for y in live) for d in ds}
                primes={d for d in ds if len(factors(d))==1}
                ghosts={d for d in ds-primes if not (set(factors(d))&live)}
                assert len(ds)==r["live_divs"] and len(primes)==r["live_prime_divs"]
                assert r["squared_mass"]==sum(v*v for v in up.values())
                assert r["prime_squared_mass"]==sum(up[v]**2 for v in primes)
                assert r["composites_all_primes_dead"]==len(ghosts)
                assert r["all_dead_squared_mass"]==sum(up[v]**2 for v in ghosts)
                after=clear(live,x)
                assert r["new_safe_upper"]==len(safe(after)-safe(live))
                live=after


def metrics(n,s,L,rs,tag):
    act=[r for r in rs if 2*r["x"]>n and r["squared_mass"]]
    full=sum(r["squared_mass"] for r in act)
    return dict(n=n,S=s,length=L,phase=tag,P_turns=len(rs),burn_turns=len(act),
                lower_half=sum(2*r["x"]<=n for r in rs),
                burn_without_live_prime=sum(r["live_prime_divs"]==0 for r in act),
                live_prime_slots=sum(r["live_prime_divs"] for r in act),
                live_composite_slots=sum(r["live_divs"]-r["live_prime_divs"] for r in act),
                composite_slots_all_primes_dead=sum(r["composites_all_primes_dead"] for r in act),
                newly_safe_upper=sum(r["new_safe_upper"] for r in rs),
                prime_share_squared_score=sum(r["prime_squared_mass"] for r in act)/full if full else 0,
                all_primes_dead_share_squared_score=sum(r["all_dead_squared_mass"] for r in act)/full if full else 0)


def write(path,rows):
    with path.open("w") as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
        w.writeheader();w.writerows(rows)


def run(binary,out):
    audit(binary)
    rows,opening=[],[]
    for n in (10_000,100_000,1_000_000):
        for s in ("topkill","prime","root","presweep_1_49"):
            L,rs=trace(binary,n,s)
            assert len(rs)==(L+1)//2
            rows.append(metrics(n,s,L,rs,"all"))
            for lo,hi in ((1,10),(11,100),(101,1000),(1001,10000),(10001,10**9)):
                part=[r for r in rs if lo<=r["P_turn"]<=hi]
                if part:rows.append(metrics(n,s,L,part,f"{lo}..{hi}" if hi<10**9 else "10001+"))
            for r in rs[:12]:
                opening.append(dict(n=n,S=s,length=L,**r,factorization=" ".join(map(str,factors(r["x"])))))
    write(out/"burn_behavior.csv",rows)
    write(out/"burn_openings.csv",opening)
    print(f"6 independent telemetry replays; {len(rows)} summaries, {len(opening)} opening moves")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("binary")
    ap.add_argument("out",type=pathlib.Path,nargs="?",default=pathlib.Path("."))
    opts=ap.parse_args()
    run(opts.binary,opts.out)
