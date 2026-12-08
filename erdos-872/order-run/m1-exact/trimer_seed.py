from itertools import product
from math import exp, floor
from pathlib import Path
from sys import argv


def emit(base,path,ct,cs,cb,cells=None,ds=1.,ts=1.):
    with open(base) as f:
        nb,gap,cp,cd,ca,nh=map(int,f.readline().split())
        rows=[list(map(int,x.split())) for x in f]
    start=cp+cd*ca;nc=start+ct*cs*cb
    mass=[1.]*nc
    if cells:
        mass=[0.]*nc
        with open(cells) as f:
            next(f)
            for line in f:
                j,ul,uh,al,ah,bl,bh,zl,zh,m=map(int,line.split())
                u=(ul+uh)/2e9;aa=[(al+ah)/2e9]
                if bh:aa.append((bl+bh)/2e9)
                if zh:aa.append((zl+zh)/2e9)
                if len(aa)==1:continue
                weight=float(m);fa=0
                for mask in range((1<<len(aa))-1):
                    selected=[a for k,a in enumerate(aa) if (mask>>k)&1]
                    om=sum(aa)-sum(selected);fa+=u/om
                    if selected:
                        b=max(v for ks in product(*(range(1,1+floor(1/a)) for a in selected))
                              if sum(k*a for k,a in zip(ks,selected))<=1.00000001
                              for v in [__import__("math").prod(ks)])
                        weight*=b/(1+b)
                mass[j]+=weight*exp(-1.1*fa)
    with open(path,"w") as out:
        print(nb,gap,cp,cd,ca,nh,ct,cs,cb,file=out)
        for row in rows:
            dst=row[:cp]+[round(w*ds) for w in row[cp:]]
            for j in range(ct*cs*cb):
                g=j//(cs*cb);lo=cp+(g*cd//ct)*ca;hi=cp+((g+1)*cd//ct)*ca
                w=sum(row[lo:hi])*mass[start+j]/sum(mass[lo:hi])*ts
                dst.append(round(w))
            print(*dst,file=out)


if __name__=="__main__":
    emit(argv[1],argv[2],*map(int,argv[3:6]),*([] if len(argv)==6 else [argv[6],*map(float,argv[7:9])]))
