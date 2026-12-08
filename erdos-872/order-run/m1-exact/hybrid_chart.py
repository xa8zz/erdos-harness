from fractions import Fraction as F
from functools import lru_cache
import json


Q=10**9
S=10**12


def emit(out,fy,tz,chart,c,maximum,local=None):
    def read(name):return json.loads((chart/name).read_text())
    b=read("v2/highrows-v2.json");f=read("v3/highrows-v3-prime-fine.json");t=read("tail3/rank-ge5-rows.json")
    assert b["Q"]==t["denominator"]==S and b["types"]==6
    old=f["tail"];new=[min(v,w) for v,w in zip(old,t["rows"])]
    theta=(F(c)-F(3,5))/F(3,10);assert 0<=theta<1
    types=[]
    if local:
        from upper_high_profile import indices,ycodes,zcodes
        direct=json.loads(local.read_text())
        assert F(direct["c"])==F(c) and maximum==2
        types=direct.get("types") or []
    @lru_cache(None)
    def inflate(v,h=21*S):
        a,d=theta.numerator,theta.denominator
        if not a:return v
        if not v or h<=v:return min(v,h)
        target=v**(d-a)*h**a;l=v-1;r=h
        while l+1<r:
            m=(l+r)//2
            if m**d<target:l=m
            else:r=m
        return r
    moments=direct.get("moment34",[21*S]*6) if local else [21*S]*6
    assert len(moments)==6 and all(isinstance(v,int) and v>=0 for v in moments)
    tail=[inflate(v) for v in new]
    if local and "tail" in direct:
        ranks=("exact5","exact6","exact7","at_least8")
        tighter=direct["tail"]
        assert set(tighter)<=set(ranks[:3])
        assert all(len(row)==6 and all(isinstance(x,int) and x>=0 for x in row) for row in tighter.values())
        for i in range(6):
            total=0
            for rank in ranks:
                v=inflate(t[rank][i]);total+=min(v,tighter[rank][i]) if rank in tighter else v
            tail[i]=min(tail[i],total)
    def iv(d,n):return [F(j,d) for j in range(n+1)]
    def hit(l,h,cuts):return tuple(j for j,(x,y) in enumerate(zip(cuts,cuts[1:])) if l<y and x<h)
    def yprofile(z):
        r,ul,uh,al,ah=z
        if maximum==4:return ("high",0)
        if r==-1:return ("high",al)
        l,h=F(ul,Q),F(uh,Q)
        if r==2:return ("dimer",hit(F(al,Q),F(ah,Q),iv(12,6)),hit(l,h,iv(9,3)))
        return ("prime",hit(l,h,[F(j,144) for j in [0,1,3,6,12,24,40,60,72]]),hit(l,h,iv(48,24)))
    def zprofile(z):
        if maximum==4:return ("other",)
        if z[0]!=1:return ("other",)
        l,h=F(z[1],Q),F(z[2],Q)
        return ("prime",hit(l,h,iv(6,3)),hit(l,h,[0,F(1,24),F(1,6)]) if h<=F(1,6) else ())
    def listprofiles(src,mapper):
        xs={};labels=[]
        for j,z in sorted(src.items()):
            assert j==len(labels)
            p=mapper(z);labels.append(xs.setdefault(p,len(xs)))
        return list(xs),labels
    for j in [k[0] for k in types]+list(range(6)):fy[len(fy)]=[-1,0,0,j,j]
    for j in range(6):tz[len(tz)]=[-1,0,0,j,j]
    ref=direct.get("refine",1) if local else 1
    ys,yi=listprofiles(fy,lambda z:(yprofile(z),ycodes(z,ref) if local else ()))
    zs,zi=listprofiles(tz,lambda z:(zprofile(z),zcodes(z,ref) if local else ()))
    print(-len(ys) if types else len(ys),len(zs),file=out)
    if types:
        print(len(types),file=out)
        for v in types:print(*v,file=out)
    print(*yi,file=out);print(*zi,file=out)
    bi={tuple(z):j for j,z in enumerate(b["profiles"])}
    assert f["bounds"]==[[str(F(j,48)),str(F(j+1,48)),str(z),str(w)]
                        for j in range(24) for z,w in [(0,F(1,24)),(F(1,24),F(1,6))]]
    for y,yd in ys:
        for z,zd in zs:
            fi=[]
            if y[0]=="high":ids=[bi[y]]
            elif y[0]=="dimer":ids=[bi["dimer",j,k] for j in y[1] for k in y[2]]
            else:
                zi=(0,) if z[0]=="other" else tuple(k+1 for k in z[1])
                ids=[bi["prime",j,k] for j in y[1] for k in zi]
                if z[0]=="prime":fi=[2*j+k for j in y[2] for k in z[2]]
            assert ids
            if local:
                ii=indices(yd,zd,direct["rows"]);assert ii
                ds=[max(direct["rows"][k][j] for k in ii) for j in range(len(types) or 6)]
            vals=[]
            for i,rr in enumerate(b["composite_rows"]):
                v=max(rr[j] for j in ids)
                if fi:v=min(v,max(f["upper"][i][j] for j in fi))
                r34=0 if maximum==4 else v-old[i]
                assert r34>=0
                v=min(inflate(r34+new[i]),inflate(r34,moments[i])+tail[i])
                if local and not types:v=min(v,tail[i]+ds[i])
                vals.append(v)
            print(*vals,*(ds+tail if types else []),file=out)
    return len(types)
