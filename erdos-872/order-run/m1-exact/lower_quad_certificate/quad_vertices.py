from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from struct import Struct,pack
from sys import argv


H=1<<28


def chart(path,nz,n3,n2,n1):
    sizes=(nz,n3,n2,n1)
    record=Struct("<8I")
    @lru_cache(maxsize=40000)
    def ts(z,j3,j2,j1):
        t4=1+F(z,nz)
        t3=2+F(j3,n3)*(t4-1)
        t2=2+F(j2,n2)*(t3-1)
        t1=2+F(j1,n1)*(t2-1)
        return t1,t2,t3,t4
    with open(path,"wb") as out:
        out.write(pack("<I",prod(sizes)))
        for idx in product(*map(range,sizes)):
            lo=ts(*idx)
            hi=ts(*(i+1 for i in idx))
            a=[t.numerator*H//t.denominator for t in lo]
            b=[-(-t.numerator*H//t.denominator) for t in hi]
            assert all(H<=x<y<2**32 for x,y in zip(a,b))
            out.write(record.pack(*a,*b))


if __name__=="__main__":
    chart(argv[1],*map(int,argv[2:]))
