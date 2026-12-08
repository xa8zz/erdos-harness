from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
import gzip
import hashlib
import json
from functools import lru_cache


@lru_cache(None)
def inflate(q,c):
    if c==F(3,5) or not q:return q
    from target_renewal import ceil_power
    assert F(3,5)<c<F(9,10)
    theta=(c-F(3,5))/F(3,10)
    return (q*ceil_power(F(21*10**12,q),theta.numerator,theta.denominator,10**12)).__ceil__()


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


def high_rows(data,b,mm,db,dc,fine=None,tail=None):
    gs=grid_groups(data,b,mm,db,dc)
    rows=[[max(row[a] for a in ids) for ids in gs] for row in data["composite_rows"]]
    if not fine and not tail:return rows
    old=[1,227,10648227,147110646,318944317,439831958]
    assert "assembly" in data and data["tail_read_from"]=="tail-combined.out"
    new=old
    if tail:
        assert tail["denominator"]==10**12 and len(tail["rows"])==6
        new=[min(a,b) for a,b in zip(old,tail["rows"])]
        rows=[[v-old[i]+new[i] for v in row] for i,row in enumerate(rows)]
    if fine and mm:
        assert fine["tail"]==old
        g=[tuple(map(F,vals)) for vals in fine["bounds"]]
        for a in range(b):
            vl,vh=F(a,2*b),F(a+1,2*b)
            for m in range(1,mm+1):
                wl,wh=F(m-1,2*mm),F(m,2*mm)
                if wh>F(1,6):continue
                ids=[j for j,(x,y,z,w) in enumerate(g) if max(vl,x)<min(vh,y) and max(wl,z)<min(wh,w)]
                assert ids
                j=6+dc*db+a*(mm+1)+m
                for i,row in enumerate(rows):
                    row[j]=min(row[j],max(fine["upper"][i][k] for k in ids)-old[i]+new[i])
    return rows


def mellin_factor(u,delta):
    if not delta:return 10**12
    k=0
    while u<F(1,2):u*=2;k+=1
    def loglo(v):
        z=(1-v)/(1+v)
        return 2*sum(z**(2*j+1)/(2*j+1) for j in range(7))
    d=delta*(k*loglo(F(1,2))+loglo(u))
    v=10**12/(1+d+d*d/2)
    return v.__ceil__()


def verify(low,chart,fine=None,tail=None,delta=F(),witness_out=None,witness_in=None):
    data=json.loads(chart.read_text())
    with gzip.open(low,"rt") as f:
        c,m,b,t,mm,db,dc,degree,*stamp=json.loads(f.readline())
        c=F(c)
        assert F(3,5)<=c<F(9,10) and t==6 and degree>=3 and stamp
        high=high_rows(data,b,mm,db,dc,json.loads(fine.read_text()) if fine else None,
                       json.loads(tail.read_text()) if tail else None)
        n=len(high[0])
        ms=[];digest=hashlib.sha256()
        for i,line in enumerate(f):
            if i<t:
                ms.append([(j,inflate(v,c)) for j,v in enumerate(high[i])])
            else:
                digest.update(line.encode())
                vals=line.split()
                assert len(vals)==n
                ms.append([(j,int(a)) for j,a in enumerate(vals) if a!="0"])
    assert len(ms)==n
    assert 0<=delta<F(1,10)
    if delta:
        prime=[F((j*mm//b)+1,2*mm) if mm else F(j+1,2*b) for j in range(b)]
        radii=[F(1,4)]*t+[F(s+1,3*db) for _ in range(dc) for s in range(db)]
        radii+=[v for v in prime for _ in range(mm+1)]
        witness_scale={v:mellin_factor(v,delta) for v in set(radii)}
        scales=[witness_scale[v] for v in radii]
    else:scales=[10**12]*n
    z=10**30
    def action(w):return [s*sum(a*w[j] for j,a in row) for s,row in zip(scales,ms)]
    if witness_in:
        witness=json.loads(witness_in.read_text())
        assert [witness[k] for k in ("c","grid","bins","memory","dimer_bins","dimer_types","degree","low_digest")]==[
            str(c-delta),m,b,mm,db,dc,degree,digest.hexdigest()]
        w=witness["weights"]
        assert len(w)==n and all(type(k)==int and k>0 for k in w)
    else:
        w=[z]*n
        for _ in range(28):
            y=action(w);h=max(y)
            w=[max(1,a*z//h) for a in y]
    bound=max(F(a,10**24*v) for a,v in zip(action(w),w))
    if witness_in:assert F(witness["ratio"])==bound
    print("low-source stamp",stamp,"grid",m,b,mm,db,dc,degree)
    print("directed chart ratio at",c-delta,bound,f"{float(bound):.10f}",bound<2,flush=True)
    if witness_out:
        witness_out.write_text(json.dumps(dict(c=str(c-delta),grid=m,bins=b,memory=mm,dimer_bins=db,
          dimer_types=dc,degree=degree,low_digest=digest.hexdigest(),ratio=str(bound),weights=w))+"\n")
    return bound


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("low",type=Path)
    p.add_argument("chart",type=Path)
    p.add_argument("--require",action="store_true")
    p.add_argument("--fine",type=Path)
    p.add_argument("--tail",type=Path)
    p.add_argument("--mellin-delta",type=F,default=F())
    p.add_argument("--witness-out",type=Path)
    p.add_argument("--witness-in",type=Path)
    a=p.parse_args()
    v=verify(a.low,a.chart,a.fine,a.tail,a.mellin_delta,a.witness_out,a.witness_in)
    if a.require:assert v<2
