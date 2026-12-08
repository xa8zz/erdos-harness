from sys import argv

from jensen_cells import jensen
from quad_sign_inputs import build
from tight_support import quad, trimer


def tri(policy,out,tg,ta,tb):
    src=out+".raw"
    jensen(policy,src,".602",4096,1024,32,tg,ta,tb,ranks=(3,),indexed=True)
    ts=trimer(tg,ta,tb)
    with open(src) as f,open(out,"w") as g:
        g.write(next(f))
        for x in f:
            z=list(map(int,x.split()))
            i,j,k,p=next(ts)
            assert [i,j,k]==z[:3]
            for h in range(2):assert z[8+2*h]<=p[2*h]<=p[2*h+1]<=z[9+2*h]
            z[8:12]=p
            print(*z[:-1],0,0,z[-1],file=g)
        assert next(ts,None) is None


def four(policy,out,nz,n3,n2,n1):
    src=out+".raw"
    sizes=(nz,n3,n2,n1)
    build(policy,".602",None,None,src,None,sizes,sizes,tight=True,indexed=True)
    qs=quad(*sizes)
    with open(src) as f,open(out,"w") as g:
        g.write(next(f))
        for x in f:
            z=list(map(int,x.split()))
            ind,p=next(qs)
            assert list(ind)==z[:4]
            for h in range(4):assert z[7+2*h]<=p[2*h]<=p[2*h+1]<=z[8+2*h]
            z[7:15]=p
            print(*z,file=g)
        assert next(qs,None) is None


if __name__=="__main__":
    f=tri if argv[1]=="3" else four
    f(*argv[2:4],*map(int,argv[4:]))
