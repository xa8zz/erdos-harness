from fractions import Fraction
from itertools import product
from pathlib import Path
from sys import argv

from allroot_aggregate import group_key
from dimer_sign_row import lower_log


LOW_CONF=(3072,768,16,96,16,6,16,6,4,4)
OLD3=(288,48,12)
OLD4=(48,16,16,16)
NEW3=(576,96,24)
NEW4=(96,32,16,16)
GROUP3=(96,16,6)
GROUP4=(16,8,4,4)


def assemble(oldraw,oldshade,new3,new4,prefix):
    old3,old4={},{}
    it3=product(range(287),range(48),range(12))
    it4=product(*map(range,OLD4))
    low=[]
    with open(oldraw) as f,open(oldshade) as g:
        assert next(f)==next(g)
        for raw,shaded in zip(f,g,strict=True):
            x=list(map(int,raw.split()))
            y=list(map(int,shaded.split()))
            assert x[:-1]==y[:-1]
            m,w=x[-1],y[-1]
            assert 0<w<=m
            bon=lower_log(m,w) if m!=w else 0
            if x[10]:
                iz,is3,s2,s1=next(it4)
                assert x[0]==288+iz*8//48*2+is3*2//16
                old4[iz,is3,s2,s1]=(m,w,bon)
            elif x[8]:
                i,j,k=next(it3)
                assert x[0]==256+((i*8//288)*2+j*2//48)*2+k*2//12
                assert x[1]==int(Fraction(i*10**9,4*288))
                old3[i,j,k]=(m,w,bon)
            else:low.append((y,bon))
        assert next(it3,None) is None and next(it4,None) is None
    bins={}
    ms=[0]*304
    cs=[0]*304
    with open(prefix+".fine","w") as f,open(new3) as g,open(new4) as h:
        count=len(low)+int(next(g))+int(next(h))
        print(count,file=f)
        def emit(z,key,bonus):
            print(*z,file=f)
            j,m=z[0],z[-1]
            ms[j]+=m
            cs[j]+=m*bonus
            if key not in bins:
                bins[key]=z
            else:
                y=bins[key]
                for k in range(1,11,2):
                    y[k]=min(y[k],z[k])
                    y[k+1]=max(y[k+1],z[k+1])
                y[-1]+=m
        for z,bonus in low:
            emit(z,group_key(z,*LOW_CONF),bonus)
        for src,old,oldmesh,mesh,bodymesh in ((g,old3,OLD3,NEW3,GROUP3),(h,old4,OLD4,NEW4,GROUP4)):
            nd=len(mesh)
            for line in src:
                z=list(map(int,line.split()))
                idx,z=z[:nd],z[nd:]
                key=tuple(i*g//n for i,g,n in zip(idx,oldmesh,mesh))
                m,w,b=old.get(key,(1,1,0))
                z[-1]=z[-1]*w//m
                assert z[-1]>0
                whole=(z[0],*(i*g//n for i,g,n in zip(idx,bodymesh,mesh)))
                emit(z,whole,b)
    with open(prefix+".body","w") as f:
        print(len(bins),file=f)
        for z in bins.values():print(*z,file=f)
    Path(prefix+".bonus").write_text(" ".join(str(c//m) for c,m in zip(cs,ms))+"\n")
    print("native fine/body cells",count,len(bins))


if __name__=="__main__":
    assemble(*argv[1:])
