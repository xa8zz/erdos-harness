from collections import defaultdict
from itertools import combinations
from math import exp, floor, log1p, prod
from sys import argv

from dimer_sign_row import L,lower_log


def shade(inp,out,bonus,t):
    rows=[];score=[];mins=defaultdict(lambda:1e30)
    with open(inp) as f:
        next(f)
        for line in f:
            z=list(map(int,line.split()));j=z[0];u=(z[1]+z[2])/2e9
            a=[(z[i]+z[i+1])/2e9 for i in range(3,len(z)-1,2) if z[i+1]]
            a=[x*(1-u)/sum(a) for x in a];v=0.
            for r in range(len(a)):
                for xx in combinations(a,r):
                    rem=1-sum(xx);om=rem-u
                    b=1;bf=1.
                    if xx:
                        b=max(1,floor((rem+xx[-1])/xx[-1]))
                        for k in range(1,r+1):
                            free=1-sum(xx[:-k])
                            ks=[max(1,floor(free/(k*x))) for x in xx[-k:]]
                            if sum(n*x for n,x in zip(ks,xx[-k:]))<=free:b=max(b,prod(ks))
                        v+=log1p(1/b)
                        for k in range(2,5):
                            room=om-(k-1)*xx[-1]
                            if room>0:bf=max(bf,k*room/om)
                    v+=.97*(u/om)/bf
            score.append(v);mins[j]=min(mins[j],v);rows.append(z)
    m=defaultdict(int);cr=defaultdict(int)
    with open(out,"w") as f:
        print(len(rows),file=f)
        for z,v in zip(rows,score):
            j=z[0];old=z[-1];w=max(1,min(old,round(old*exp(-t*(v-mins[j])))))
            assert 0<w<=old
            m[j]+=w;cr[j]+=w*(lower_log(old,w) if old!=w else 0)
            z[-1]=w;print(*z,file=f)
    with open(bonus,"w") as f:print(*(cr[j]//m[j] for j in range(len(m))),file=f)


if __name__=="__main__":
    shade(*argv[1:4],float(argv[4]))
