from fractions import Fraction as F
from math import lcm
from pathlib import Path
from random import Random
from subprocess import check_call,check_output
from tempfile import TemporaryDirectory
from sys import argv


def main():
    rng=Random(603212)
    qs=[];grid={5:[28,28,28,32,80],6:[14,14,14,14,24,48],7:[8,8,8,8,8,16,32]}
    for r,g in grid.items():
        for z in range(44):
            if z<2:j=[(n-1)*z for n in g]
            elif z<4:j=[(n-1)*((i+z)%2) for i,n in enumerate(g)]
            elif z<6:j=[rng.randrange(n) for n in g];j[-1]=0
            else:j=[rng.randrange(n) for n in g]
            qs.append((r,g,j))
    s="".join(" ".join(map(str,[r]+g+j))+"\n" for r,g,j in qs)
    with TemporaryDirectory() as tmp:
        probe=Path(tmp)/"tail-probe"
        check_call(["g++","-O2","-std=c++20",f"-I{Path(argv[1]).resolve()}",
                    str(Path(__file__).with_name("h11-tail-probe.cpp")),"-o",str(probe)])
        out=check_output([str(probe)],input=s,text=True)
    Q=10**9; nmask=nv=ncomb=0
    for (r,g,j),line in zip(qs,out.splitlines(),strict=True):
        it=iter(map(int,line.split()));ulo=next(it);ab=[(next(it),next(it)) for i in g]
        caps=[tuple(next(it) for i in range(4)) for m in range(2**r-1)]
        assert list(it)==[]
        for trial in range(3):
            # Near cell-face extremes exercise alternating signed atom extrema.
            x=[(F(b)+F(1 if trial!=1 else 996,997) if trial<2 else F(b)+F(rng.randrange(1,997),997))/n for b,n in zip(j,g)]
            t=[0]*r;t[-1]=1+x[-1]
            for i in range(r-2,-1,-1):t[i]=2+x[i]*(t[i+1]-1)
            a=[];v=F(1)
            for b in t:y=v/b;a.append(y);v-=y
            assert all(lb<=y*Q<=ub for (lb,ub),y in zip(ab,a))
            assert ulo<=v*Q
            d=lcm(*(y.denominator for y in a),v.denominator);cost=[int(y*d) for y in a];rem=int(v*d)
            pm=[0]*2**r;cm=[0]*2**r
            def go(i,p,m,s):
                nonlocal ncomb
                if i==r:
                    pm[m]=max(pm[m],p);cm[m]=max(cm[m],p*(d-s));ncomb+=1;return
                c=cost[i]
                for n in range((d-s)//c+1):
                    go(i+1,p*max(1,n),m|((n>0)<<i),s+n*c)
            go(0,1,0,0)
            for m,(bank_b,bank_c,ob,oc) in enumerate(caps):
                assert bank_b>=pm[m] and ob>=pm[m],(r,j,trial,m,pm[m],bank_b,ob)
                assert bank_c==2**64-1 or bank_c*rem>=cm[m]*Q,(r,j,trial,m,bank_c)
                assert oc==2**64-1 or oc*d>=cm[m]*Q,(r,j,trial,m,oc)
                nmask+=1
            nv+=1
    print(f"{len(qs)} source cells, {nv} exact rational roots, {nmask} mask sets, {ncomb} feasible integral count vectors: all 4 upper envelopes valid")


if __name__=="__main__":main()
