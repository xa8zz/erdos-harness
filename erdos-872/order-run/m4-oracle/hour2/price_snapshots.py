import csv
from fractions import Fraction as F
from math import ceil,floor
from pathlib import Path
import sys
from means import Mean

HERE=Path(__file__).resolve().parent
SRC=HERE/"core-freeze"


def rows(p):
    with p.open() as f:return list(csv.DictReader(f))


def main(mode):
    inputs=rows(SRC/f"{mode}-fibers.csv")
    meta=rows(SRC/f"{mode}-matches.csv")
    fmt=lambda r:(r["n"],r["Y"],r["starter"],r["p_policy"],r["s_policy"],r["core_priority"])
    headers=["n","Y","starter","p_policy","s_policy","core_priority"]
    maxq=max(int(x['q']) for x in inputs)
    oracle=Mean(maxq)
    cache={}
    for z in rows(HERE/"core-full-48.csv"):
        cache[int(z["mask"],16)]=tuple(F(z[k])for k in ("temperature","mean"))
    band={}
    for r in inputs:
        n,Y,q,m=map(int,[r["n"],r["Y"],r["q"],int(r["factor_mask"],16)])
        assert n//Y>=max(int(a["tail_floor"]) for a in meta if int(a["n"])==n)
        if m not in cache:
            _,_,t,v=oracle.get(m);cache[m]=t,v
        t,v=cache[m];cnt=int(r["untouched_p"]);key=fmt(r)
        vk,rk,h=band.get(key,(F(0),0,F(0)))
        band[key]=(vk+cnt*v,rk+cnt,max(h,t) if cnt else h)
    with (HERE/f"phi-{mode}.csv").open("w") as f:
        out=csv.writer(f,lineterminator="\n")
        out.writerow(headers+["core_D_mask","untouched_fibers","Phi","max_temperature","standalone_starter",
                             "guaranteed_lower","guaranteed_upper","actual_untouched_v","actual_remainder_v","full_v"])
        for a in meta:
            key=fmt(a);v,c,t=band.get(key,(F(0),0,F(0)))
            assert c==int(a["untouched_fibers"])
            low,hi=(v,v+t) if a["next_at_clear"]=="P" else (v-t,v)
            out.writerow([*key,a["core_D_mask"],c,v,t,a["next_at_clear"],ceil(low),floor(hi),
                          a["untouched_v"],a["remainder_v"],a["v"]])
    print(mode,len(inputs),"fiber classes across matches",len(cache),"priced masks including cached full boards",flush=True)


if __name__=="__main__":
    main(sys.argv[1])
