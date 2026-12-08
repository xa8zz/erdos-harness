from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import csv
from means import Mean,bits

base=Path(__file__).resolve().parent
n=10**7;Y=12;g=Mean(Y)
with (base/"core-freeze"/"mean-input.csv").open() as f:
    rows=[r for r in csv.DictReader(f) if int(r["n"])==n]
counts={}
for r in rows:
    q=int(r["q"]);c=int(r["untouched_p"])
    assert counts.get(q,c)==c
    counts[q]=c
assert sum(counts.values())==598160
ideals=[m for m in range(1,1<<Y,2) if all(not g.down[i]&~m for i in bits(m))]
f={m:sum(c*g.get(m&((1<<q)-1))[3] for q,c in counts.items()) for m in ideals}
first=None;checks=violations=0;rows=[]
for m in ideals:
    for i in range(1,Y):
        h=1<<i
        if m&h or (m|h)not in f:continue
        v=f[m|h]-f[m];assert v>=0
        rows.append((hex(m),i+1,v))
        for j in range(1,Y):
            z=1<<j
            if z==h or m&z or (m|z)not in f:continue
            # It suffices to test adjacent larger states D⊂D+{j}.
            vv=f[m|z|h]-f[m|z];checks+=1
            if vv>v:
                violations+=1
                if first is None:first=hex(m),i+1,j+1,v,vv
with (base/"core-marginals-10m.csv").open("w")as out:
    w=csv.writer(out,lineterminator="\n");w.writerow(["mask_including_1","added_integer","exact_increase_Phi"]);w.writerows(rows)
with (base/"core-envelopes-10m.csv").open("w")as out:
    w=csv.writer(out,lineterminator="\n");w.writerow(["core_count_except_1","min_mask_including_1","minimum_Phi","max_mask_including_1","maximum_Phi"])
    for k in range(1,Y+1):
        scores=[(f[m],m)for m in ideals if m.bit_count()==k]
        lo=min(scores);hi=max(scores);w.writerow([k-1,hex(lo[1]),lo[0],hex(hi[1]),hi[0]])
print("core downsets",len(f),"admissible adds",len(rows),"diminishing marginal tests",checks,
      "violations",violations,"first",first)

g=Mean(15);D={1,2,3,4,5,6,10}
v=[g.get(sum(1<<(i-1)for i in D|more))[3] for more in [set(),{8},{15},{8,15}]]
assert v==[F(11,4),F(3),F(23,8),F(13,4)]
with (base/"core-freeze"/"sensitivity-fibers.csv").open()as ff:
    allrows=list(csv.DictReader(ff))
qtail=sum(int(r["untouched_p"]) for r in allrows if int(r["n"])==n and int(r["Y"])==48
          and r["starter"]=="P" and r["p_policy"]=="raw" and r["s_policy"]=="raw"
          and r["core_priority"]=="force" and int(r["q"])>=15)
print("q>=15 actual unit means",v,"10M Y=48 mixed difference",F(qtail,8),"from",qtail,"fiber roots")
