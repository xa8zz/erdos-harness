import io, gzip, json, os, sys
from pathlib import Path
from subprocess import check_call,check_output
from tempfile import TemporaryDirectory
from math import gcd


b=Path(sys.argv[1]).resolve()
p="5febc45:erdos-872/order-run/m2-upper/quotient_chart/"
git=Path(sys.argv[2]).resolve()
sys.path.insert(0,str(b))
from hybrid_chart import emit


with TemporaryDirectory() as d:
    tmp=Path(d)
    def source(rel):
        f=tmp/rel;f.parent.mkdir(exist_ok=True)
        f.write_bytes(check_output(["git","show",p+rel],cwd=git))
        try:return json.loads(f.read_text())
        except json.JSONDecodeError:return f.read_text()
    v2=source("v2/highrows-v2.json");v3=source("v3/highrows-v3-prime-fine.json");ranks=source("tail3/rank-ge5-rows.json")
    v2tail=list(map(int,source("v2/tail-combined.out").split()))
    assert v2tail==v3["tail"]
    assert all(x==a+b+t for i,t in enumerate(v3["tail"]) for x,a,b in zip(v3["upper"][i],v3["rank3"][i],v3["rank4"][i]))
    data=gzip.decompress((b/"highshapes-banked.json.gz").read_bytes());(tmp/"local.json").write_bytes(data)
    sz=json.loads(data);top=[0,1,2,3,4,5]
    fy={i:x for i,x in enumerate([[1,0,90000000,910000000,1000000000],[1,37000000,200000000,800000000,963000000],[2,100000000,200000000,420000000,480000000],[2,250000000,333333334,333333333,500000000]])}
    tz={i:x[:] for i,x in fy.items()};o=io.StringIO()
    emit(o,fy,tz,tmp,".601",2,tmp/"local.json")
    lines=o.getvalue().splitlines();ny,nz=map(int,lines[0].split());nr=-ny*nz;nh=int(lines[1]);typ=nh+6
    groups=[int(lines[2+i].split()[0]) for i in range(nh)]+top
    rows=[list(map(int,x.split())) for x in lines[nh+4:]];assert len(rows)==nr
    lev=[17,23,91,204,991,4722];nt=3
    vals=[[lev[(i*(k+1)+i//11+k)%len(lev)] for k in range(nt)] for i in range(typ)]
    flat=" ".join(map(str,[typ,nr,nt]+groups+[v for a in vals for v in a]))+"\n"+"\n".join(" ".join(map(str,rr)) for rr in rows)
    probe=tmp/"high-probe"
    check_call(["g++","-O2","-std=c++20",f"-I{b}",
                str(Path(__file__).with_name("h11-high-probe.cpp")),"-o",str(probe)])
    ans=[(int(x)<<64)+int(y) for x,y in (ln.split() for ln in check_output([probe],input=flat,text=True).splitlines())]
    hits=0;ambiguities=0
    for q,rr in enumerate(rows):
        caps=rr[:6];ds=rr[6:];assert len(ds)==typ
        for k in range(nt):
            z=0
            for g in top:
                # LP dual, no serial cap allocation; one scalar breakpoint per value.
                bins=[0]*len(lev)
                for j,dj in enumerate(ds):
                    if groups[j]==g:bins[lev.index(vals[j][k])]+=dj
                z+=min(u*caps[g]+sum(m*max(0,v-u) for m,v in zip(bins,lev)) for u in [0]+lev)
                if sum(bins)>caps[g]>max(bins):ambiguities+=1
            assert z==ans[k*nr+q]
            hits+=1
    print(f"{len(rows)} actual profiled cap maps, {typ} types, {hits} exact high actions against 6-bin independent LP dual; {ambiguities} active multilevel-cap cases; original tail identities exact")
