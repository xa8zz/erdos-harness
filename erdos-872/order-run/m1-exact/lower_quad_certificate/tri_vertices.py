from fractions import Fraction as F
from struct import pack,Struct
from sys import argv

from tight_support import Q,trimer_chart


def ceil(x):
    return -(-Q*x.numerator//x.denominator)


def emit(path,tg,ta,tb):
    count=0
    record=Struct("<4I")
    with open(path,"wb") as out:
        out.write(pack("<I",0))
        for _,_,poly in trimer_chart(tg,ta):
            assert 2*len(poly)<128
            data=[]
            for y in (F(k,tb) for k in range(tb+1)):
                data.append(b"".join(record.pack(ceil(u),ceil(a),ceil(l+w*y),ceil(l-w*y))
                                     for u,a,l,w in poly))
            for k in range(tb):
                out.write(bytes((2*len(poly),)))
                out.write(data[k])
                out.write(data[k+1])
                count+=1
        out.seek(0)
        out.write(pack("<I",count))
    print("vertex charts",count)


if __name__=="__main__":
    emit(argv[1],*map(int,argv[2:]))
