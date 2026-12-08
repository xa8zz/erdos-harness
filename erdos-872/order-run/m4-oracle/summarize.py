import csv
from math import exp,log
from pathlib import Path
import sys


def read(file):
    with open(file) as f:return list(csv.DictReader(f))


def write(file,head,rows):
    with open(file,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(head);w.writerows(rows)


def fit(x,y):
    mx=sum(x)/len(x);my=sum(y)/len(y)
    slope=sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x)
    return my-slope*mx,slope


base=Path(__file__).resolve().parent
if len(sys.argv)>1 and sys.argv[1]=="pack":
    names=sys.argv[2:]
    rows=[(Path(name).stem,*r.values()) for name in names for r in read(base/name)]
    hdr=list(read(base/names[0])[0])
    assert all(list(read(base/name)[0])==hdr for name in names)
    write(base/"screening.csv",["experiment"]+hdr,rows)
    print("screened games:",len(rows))
old=read(base/"../a3-empirical/exact_growth.csv")
write(base/"starter-exact.csv",["n","L_P","L_S","P_div_S"],
      [(d["n"],d["L_P"],d["L_S"],f'{int(d["L_P"])/int(d["L_S"]):.8f}') for d in old])

frames=[read(f) for f in sorted(base.glob("matrix-[0-9]*.csv"))]
summary=[]
for a in frames:
    n=int(a[0]["n"])
    pset={r["P"] for r in a};sset={r["S"] for r in a}
    assert len(a)==len(pset)*len(sset)*2 and len({(r["P"],r["S"],r["starter"]) for r in a})==len(a)
    for t in "PS":
        d={(r["P"],r["S"]):int(r["length"]) for r in a if r["starter"]==t}
        lower=max(min(d[p,s] for s in sset) for p in pset)
        upper=min(max(d[p,s] for p in pset) for s in sset)
        p=";".join(sorted(p for p in pset if min(d[p,s] for s in sset)==lower))
        s=";".join(sorted(s for s in sset if max(d[p,s] for p in pset)==upper))
        summary.append([n,t,lower,upper,p,s])
write(base/"matrix-summary.csv",["n","starter","pure_maximin","pure_minimax","P_argmax","S_argmin"],sorted(summary))

data=sum(frames,[])
for f in sorted(base.glob("matched-*m.csv")):data+=read(f)
P="p-u0-u-3-1-0.25~ord";S="w-a-1-2-0-0~p1.5"
z={(int(r["n"]),r["starter"]):int(r["length"]) for r in data if r["P"]==P and r["S"]==S}
sizes=sorted(n for n,t in z if t=="P" and (n,"S") in z)
pts=[];fits=[]
for i,n in enumerate(sizes):
    p,s=z[n,"P"],z[n,"S"];row=[n,p,s,f"{p/s:.8f}",f"{p*log(n)/n:.8f}",f"{s*log(n)/n:.8f}"]
    for t in "PS":
        if not i:row.append("");continue
        m=sizes[i-1]
        slope=log((z[m,t]/m)/(z[n,t]/n))/log(log(n)/log(m))
        row.append(f"{slope:.8f}")
    pts.append(row)
write(base/"matched-scaling.csv",["n","length_P","length_S","P_div_S","P_by_n_over_log","S_by_n_over_log","local_alpha_P","local_alpha_S"],pts)
for t in "PS":
    x=[log(log(n)) for n in sizes];y=[log(z[n,t]/n) for n in sizes]
    b,k=fit(x,y)
    for alpha in [-k,.551,.65,.7,.75,.79,.85,1]:
        gamma=0.
        if alpha!=-k:
            c,gamma=fit([log(u) for u in x],[v+alpha*u for u,v in zip(x,y)])
        else:c=b
        err=max(abs(exp(c-alpha*u+gamma*log(u)-v)-1) for u,v in zip(x,y))
        fits.append([t,len(sizes),alpha,gamma,exp(c),err])
write(base/"finite-fits.csv",["starter","boards","alpha","gamma","C","max_relative_error"],fits)
