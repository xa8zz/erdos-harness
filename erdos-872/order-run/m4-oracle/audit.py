import argparse
from collections import Counter
from functools import cache
from itertools import product
import csv
import math
import subprocess


def labels(b, sf):
    bins = [i + 1 for i, count in enumerate(b) for _ in range(count)]
    def gen(i, rem, z):
        if i == len(bins):
            if any(z):
                yield tuple(z)
            return
        for k in range(min(1 if sf else rem, rem // bins[i]) + 1):
            yield from gen(i + 1, rem - k * bins[i], z + [k])
    return bins, list(gen(0,len(b),[]))


def raw(v):
    nb = [sum(1 << j for j, y in enumerate(v) if
              all(i >= k for i,k in zip(x,y)) or all(i <= k for i,k in zip(x,y))) for x in v]
    def bits(m):
        while m:
            h = m & -m
            yield h.bit_length()-1
            m -= h
    @cache
    def val(mask,s):
        return 1 + (min if s else max)(val(mask & ~nb[i],not s) for i in bits(mask)) if mask else 0
    return nb,bits,val


def check_simplex(exe):
    cases=options=0
    for m in range(1,6):
        for b in set([(1,)*m,(2,)+(1,)*(m-1),(2,)*m]):
            for sf in [0,1]:
                bn,v=labels(b,sf)
                if len(v)>22:continue
                nb,bits,val=raw(v)
                full=(1<<len(v))-1
                args=[exe,str(m),"labels",":".join(map(str,b)),"0","sf" if sf else "powers"]
                line=subprocess.check_output(args+["values","12"],text=True).split(",")
                assert [len(v),val(full,False),val(full,True)]==[int(line[i]) for i in (5,7,8)],(m,b,sf,line)
                a=list(csv.reader(subprocess.check_output(args+["spectrum","12"],text=True).splitlines()))
                for s in [0,1]:
                    got=Counter()
                    for row in a:
                        if row[5]==("S" if s else "P"):got[int(row[8])]+=int(row[7])
                    want=Counter(1+val(full&~nb[i],not s) for i in bits(full))
                    assert got==want,(m,b,sf,got,want)
                    options+=sum(want.values())
                cases+=1
    return cases,options


def collision():
    for m in range(2,7):
        for b in [(2,)+(1,)*(m-1),(2,)*m,(3,)+(1,)*(m-1)]:
            for sf in [True,False]:
                bn,v=labels(b,sf)
                if len(v)>28:continue
                nb,bits,val=raw(v);full=(1<<len(v))-1;paths={full:()}
                profile=[tuple(tuple(sorted(e for e,i in zip(x,bn) if i==j and e)) for j in range(1,m+1)) for x in v]
                for depth in range(1,6):
                    new={}
                    for mask,p in paths.items():
                        for i in bits(mask):
                            nxt=mask&~nb[i]
                            if nxt not in new:new[nxt]=p+(v[i],)
                    seen={}
                    for mask,p in new.items():
                        key=tuple(sorted(Counter(profile[j] for j in bits(mask)).items()))
                        pair=val(mask,0),val(mask,1)
                        if key in seen and pair!=seen[key][1]:
                            old,oldval,oldpath=seen[key]
                            return dict(M=m,b=b,squarefree=sf,labels=bn,depth=depth,
                                    path_A=oldpath,remaining_A=[v[j] for j in bits(old)],values_A=oldval,
                                    path_B=p,remaining_B=[v[j] for j in bits(mask)],values_B=pair)
                        seen[key]=(mask,pair,p)
                    paths=new
    raise AssertionError("no histogram collision")


def check_extrema(exe):
    count=0
    for rule in ["P","S","PS","none"]:
        got={int(row[0]):tuple(map(int,row[2:4])) for row in csv.reader(
            subprocess.check_output([exe,"2","30",rule,"14"],text=True).splitlines())}
        for n in range(2,31):
            nums=list(range(2,n+1))
            over=[sum(1<<i for i,w in enumerate(nums) if w>z and w%z==0) for z in nums]
            under=[sum(1<<i for i,w in enumerate(nums) if w<z and z%w==0) for z in nums]
            @cache
            def val(m,s):
                if not m:return 0
                return 1+(min if s else max)(
                    val(m&~(over[i]|under[i]|1<<i),not s) for i in range(n-1) if m>>i&1 and
                    not (s and "S" in rule and under[i]&m or not s and "P" in rule and over[i]&m))
            assert got[n]==tuple(val((1<<(n-1))-1,s) for s in [False,True]),(n,rule,got[n])
            val.cache_clear();count+=2
    print("unpruned extrema comparisons:",count)


def replay(exe,n,p,s,start):
    r=subprocess.run([exe,str(n),p,s,start,"none","trace"],capture_output=True,text=True,check=True)
    path=[(a,int(x)) for a,x in map(str.split,r.stderr.splitlines())]
    live=set(range(2,n+1))
    divs=[{a for a in range(2,t) if t%a==0} for t in range(n+1)]
    def prime(t):return t>=2 and not divs[t]
    def rank(t):
        ps=[d for d in divs[t]|{t} if prime(d)]
        om=0
        for q in ps:
            while t%q==0:t//=q;om+=1
        return len(ps),om
    def num(st):return -float(st[3:]) if st.startswith("neg") else float(st)
    roots=set()
    for t in range(2,n+1):
        sp=min(divs[t] or [t])
        if t*sp>n and not roots&divs[t]:roots.add(t)
    for k,(side,x) in enumerate(path):
        assert side==("S" if (start=="S")^(k%2==1) else "P") and x in live
        down={y:divs[y]&live for y in live}
        mults={y:set(range(2*y,n+1,y))&live for y in live}
        deg={y:len(down[y])+len(mults[y]) for y in live}
        if side=="P":
            if p=="burnsq":scope,src,exp,pen,comp="t","u",2.,0.,1.
            else:
                _,scope,src,e,l,c=p.split("~")[0].split("-");exp,pen,comp=map(float,(e,l,c))
            def elig(z):
                if scope=="a":return True
                if scope=="t":return 2*z>n
                return (len(mults[z]) if scope[0]=="u" else n//z-1)<=int(scope[1:])
            th={y:(len(mults[y]) if src=="u" else sum(t>n//2 for t in mults[y]))**exp for y in live}
            pflags=p.split("~")[1:];shape=next((f for f in pflags if not f.startswith(("b","c"))),"flat")
            def coef(d):
                if shape=="flat":return 1 if prime(d) else comp
                dist,om=rank(d)
                return comp**({"pp":int(dist>1),"dist":dist-1,"ord":om-1}[shape])
            def pscore(z):
                ans=sum(th[d]*coef(d) for d in down[z])
                for f in pflags:
                    if not f.startswith(("b","c")):continue
                    width,bonus=map(float,f[1:].split(":"))
                    pr=sorted(d for d in down[z] if prime(d))
                    band=lambda d:math.floor(math.log(math.log(d))/width)
                    ans+=bonus*sum(math.sqrt(th[d]*th[e]) for i,d in enumerate(pr) for e in pr[:i]
                                   if (band(d)==band(e))==(f[0]=="b"))
                return ans/(1+pen*(n//z-1))
            score={z:pscore(z) for z in live if elig(z)}
            best=max(score.values(),default=0)
            if best:
                assert x in score and math.isclose(score[x],best,rel_tol=2e-13),(k,side,x,score.get(x),best)
                ties=[z for z in score if score[z]==score[x]]
                assert x==max(ties),(k,x,ties)
            elif any(deg.values()):assert deg[x]==min(v for v in deg.values() if v)
        else:
            flags=s.split("~")[1:];brief=s.split("~")[0]
            switches=[t for t in flags if t.startswith("x")]
            op=k//2+1
            if switches and int(switches[0][2:].split(":")[0])<=op<=int(switches[0].split(":")[1]):
                brief={"t":"topkill","p":"prime","m":"maxdeg","d":"divkill"}[switches[0][1]];flags=[]
            if brief in ("prime","maxdeg","divkill"):
                if brief=="prime":assert x==min((d for d in live if prime(d)),default=min(live))
                elif brief=="maxdeg" or max(map(len,mults.values()))==0:assert deg[x]==max(deg.values())
                else:assert len(mults[x])==max(map(len,mults.values()))
                live-=down[x]|mults[x]|{x}
                continue
            if brief=="topkill":scope,e,offset,root,bias="t",0.,1.,0.,0.
            else:
                _,scope,a,b,c,d=brief.split("-")
                e,offset,root,bias=map(num,(a,b,c,d))
            def wt(t):
                if scope=="m" and mults[t] or scope=="t" and 2*t<=n:return 0
                d=deg[t] if scope=="a" else len(down[t])
                if "pr" in flags:d=sum(prime(q) for q in down[t])
                if "hi" in flags:d=len(divs[t])
                return math.floor(65536*((offset+1)/(offset+d))**e+.5)
            w={t:wt(t) for t in live}
            def boost(d):
                z=1
                for f in flags:
                    if f in ("hi","pr") or f.startswith(("v","x","a")):continue
                    if f[0]=="p" and prime(d) or f[0]=="q" and rank(d)[0]==1 or f[0]=="e" and rank(d)[1]==2:z*=num(f[1:])
                return z
            score={d:sum(w[t] for t in mults[d])*(math.log1p(d)**bias*(1+root*(d in roots))*boost(d)) for d in live}
            b=max(score.values())
            if b:
                looks=[a for a in flags if a.startswith("v")]
                if looks:
                    parts=looks[0][1:].split(":");K=int(parts[0]);pw=num(parts[1]);offset=float(parts[2]) if len(parts)>2 else 1.
                    candidates=sorted((d for d in live if score[d]),key=lambda d:(-score[d],d))[:K]
                    pot=lambda d:(1+d/offset)**(-pw)
                    anticip=next((f for f in flags if f.startswith("a")),None)
                    if anticip:
                        rk,penalty,comp=map(float,anticip[1:].split(":"))
                        def burn(z,gone):return sum((1 if prime(d) else comp)*len(mults[d]-gone)**2 for d in down[z]-gone)
                        allreply=[(burn(z,set()),z) for z in live if 2*z>n]
                        reply=[z for v,z in sorted(allreply,reverse=True)[:int(rk)] if v]
                    def drop(d):
                        gone=down[d]|mults[d]|{d}
                        v=sum(pot(deg[t]) if t in gone else pot(deg[t])-pot(len((down[t]|mults[t])-gone)) for t in live)
                        if anticip:v-=penalty*math.sqrt(max([0]+[burn(z,gone) for z in reply if z not in gone]))
                        return v
                    vals={d:drop(d) for d in candidates}
                    assert x in vals and vals[x]>=max(vals.values())-2e-9,(k,x,vals)
                else:
                    assert math.isclose(score[x],b,rel_tol=2e-13),(k,side,x,score[x],b)
                    assert x==min(d for d in live if score[d]==score[x])
            else:assert deg[x]==max(deg.values())
        live-=down[x]|mults[x]|{x}
    assert not live and len(path)==int(r.stdout.split(",")[5])
    return len(path)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("mode");ap.add_argument("exe",nargs="?");a=ap.parse_args()
    if a.mode=="bins":print("independent bin boards / forced starter-option values:",check_simplex(a.exe))
    elif a.mode=="collision":print(collision())
    elif a.mode=="extrema":check_extrema(a.exe)
    elif a.mode=="real":
        tests=list(product([35,90,177,350],["burnsq","p-u0-u-2-1-0.03","p-a-t-2-0-0.25","p-i1-u-3-1-2"],
                           ["topkill","w-t-0-1-0-0","w-m-1-1-0-0","w-a-0.5-4-1-0.5","w-a-2-1-0-1"],["P","S"]))
        print("independent real-board traces / checked moves:",len(tests),sum(replay(a.exe,*x) for x in tests))
    elif a.mode=="evolve":
        tests=list(product([45,131],["p-u3-u-3-1-0.25~ord","p-t-u-2-0-0.1~pp","p-u0-t-1-1-0.25~dist"],
                           ["w-a-1-2-0-neg0.5~p2","w-a-1-2-0-0~p1.5~v5:1","w-m-neg1-2-0-0~pr~q2",
                            "w-a-1-4-0-0~xd3:12","w-t-2-1-0-0~xp1:15","w-a-1-1-0-0~hi~e2"],
                           ["P","S"]))
        print("evolved traces / checked moves:",len(tests),sum(replay(a.exe,*x) for x in tests))
    elif a.mode=="paired":
        tests=list(product([45,113,181],["p-u3-u-3-1-0.25~ord~b0.5:2","p-t-t-2-0-0.1~c1:1"],
                           ["w-a-1-2-0-0~p1.5~v3:0.5~a5:2:0.1","w-m-1-1-0-0~v8:1~a8:0.25:1"],["P","S"]))
        print("multi-prime and counter-reply traces / checked moves:",len(tests),sum(replay(a.exe,*x) for x in tests))
