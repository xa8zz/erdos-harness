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


def replay(exe,n,p,s,start):
    r=subprocess.run([exe,str(n),p,s,start,"none","trace"],capture_output=True,text=True,check=True)
    path=[(a,int(x)) for a,x in map(str.split,r.stderr.splitlines())]
    live=set(range(2,n+1))
    divs=[{a for a in range(2,t) if t%a==0} for t in range(n+1)]
    def prime(t):return t>=2 and not divs[t]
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
                _,scope,src,e,l,c=p.split("-");exp,pen,comp=map(float,(e,l,c))
            def elig(z):
                if scope=="a":return True
                if scope=="t":return 2*z>n
                return (len(mults[z]) if scope[0]=="u" else n//z-1)<=int(scope[1:])
            th={y:(len(mults[y]) if src=="u" else sum(t>n//2 for t in mults[y]))**exp for y in live}
            score={z:sum(th[d]*(1 if prime(d) else comp) for d in down[z])/(1+pen*(n//z-1)) for z in live if elig(z)}
            best=max(score.values(),default=0)
            if best:
                assert x in score and math.isclose(score[x],best,rel_tol=2e-13),(k,side,x,score.get(x),best)
                ties=[z for z in score if score[z]==score[x]]
                assert x==max(ties),(k,x,ties)
            elif any(deg.values()):assert deg[x]==min(v for v in deg.values() if v)
        else:
            if s=="topkill":scope,e,offset,root,bias="t",0.,1.,0.,0.
            else:
                _,scope,a,b,c,d=s.split("-")
                e,offset,root,bias=map(float,(a,b,c,d))
            def wt(t):
                if scope=="m" and mults[t] or scope=="t" and 2*t<=n:return 0
                d=deg[t] if scope=="a" else len(down[t])
                return math.floor(65536*((offset+1)/(offset+d))**e+.5)
            w={t:wt(t) for t in live}
            score={d:sum(w[t] for t in mults[d])*math.log1p(d)**bias*(1+root*(d in roots)) for d in live}
            b=max(score.values())
            if b:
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
    elif a.mode=="real":
        tests=list(product([35,90,177,350],["burnsq","p-u0-u-2-1-0.03","p-a-t-2-0-0.25","p-i1-u-3-1-2"],
                           ["topkill","w-t-0-1-0-0","w-m-1-1-0-0","w-a-0.5-4-1-0.5","w-a-2-1-0-1"],["P","S"]))
        print("independent real-board traces / checked moves:",len(tests),sum(replay(a.exe,*x) for x in tests))
