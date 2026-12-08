from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
import gzip
import json


def grid_groups(data,b,mm,db,dc):
    assert data["types"]==6 and data["Q"]==10**12 and db>0
    labels=data.get("profiles") or [[kind,i] for kind,n in (("high",6),("dimer",6),("prime",8)) for i in range(n)]
    assert all(len(row)==len(labels) for row in data["composite_rows"])
    groups=[[j for j,z in enumerate(labels) if z==["high",i]] for i in range(6)]
    for i in range(dc):
        for s in range(db):
            groups.append([j for j,(kind,k,*v) in enumerate(labels)
                           if kind=="dimer" and k*dc<(i+1)*6 and i*6<(k+1)*dc and
                           (not v or v[0]*db<(s+1)*3 and s*3<(v[0]+1)*db)])
    cuts=[0,1,3,6,12,24,40,60,72]
    for i in range(b):
        for s in range(mm+1):
            groups.append([j for j,(kind,k,*v) in enumerate(labels) if kind=="prime" and
                           cuts[k]*b<(i+1)*72 and i*72<cuts[k+1]*b and
                           (not v or not mm or v[0]==0==s or v[0] and s and
                            (v[0]-1)*mm<s*3 and (s-1)*3<v[0]*mm)])
    assert all(groups)
    return groups


def verify(low,chart):
    data=json.loads(chart.read_text())
    with gzip.open(low,"rt") as f:
        c,m,b,t,mm,db,dc,degree,*stamp=json.loads(f.readline())
        assert c=="3/5" and t==6 and degree>=3 and stamp
        gs=grid_groups(data,b,mm,db,dc)
        n=len(gs)
        ms=[]
        for i,line in enumerate(f):
            if i<t:
                row=data["composite_rows"][i]
                ms.append([(j,max(row[a] for a in ids)) for j,ids in enumerate(gs)])
            else:
                vals=line.split()
                assert len(vals)==n
                ms.append([(j,int(a)) for j,a in enumerate(vals) if a!="0"])
    assert len(ms)==n
    z=10**30
    w=[z]*n
    def action(w):return [sum(a*w[j] for j,a in row) for row in ms]
    for _ in range(28):
        y=action(w);h=max(y)
        w=[max(1,a*z//h) for a in y]
    bound=max(F(a,10**12*v) for a,v in zip(action(w),w))
    print("low-source stamp",stamp,"grid",m,b,mm,db,dc,degree)
    print("directed chart ratio",bound,f"{float(bound):.10f}",bound<2,flush=True)
    return bound


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("low",type=Path)
    p.add_argument("chart",type=Path)
    p.add_argument("--require",action="store_true")
    a=p.parse_args()
    v=verify(a.low,a.chart)
    if a.require:assert v<2
