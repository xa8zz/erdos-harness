from gzip import compress,decompress
from lzma import open as xopen
from pathlib import Path
from struct import Struct
from sys import argv

from dimer_sign_row import lower_log


U64=Struct("<Q")


def export(policy,shade,stem):
    Path(stem+".policy.gz").write_bytes(compress(Path(policy).read_bytes(),mtime=0))
    with open(shade) as inp,xopen(stem+".weights.xz","wb",preset=9) as out:
        n=int(next(inp))
        out.write(U64.pack(n))
        count=0
        for ln in inp:
            out.write(U64.pack(int(ln.rsplit(maxsplit=1)[-1])))
            count+=1
        assert n==count


def restore(stem,raw,policy,shade,credit):
    Path(policy).write_bytes(decompress(Path(stem+".policy.gz").read_bytes()))
    mass=[0]*304
    logs=[0]*304
    with open(raw) as inp,xopen(stem+".weights.xz","rb") as ws,open(shade,"w") as dst:
        n=int(next(inp))
        assert n==U64.unpack(ws.read(8))[0]
        print(n,file=dst)
        count=0
        for ln in inp:
            z=list(map(int,ln.split()))
            j,m=z[0],z[-1]
            w=U64.unpack(ws.read(8))[0]
            assert 0<w<=m
            print(*z[:-1],w,file=dst)
            mass[j]+=w
            if m!=w:logs[j]+=w*lower_log(m,w)
            count+=1
        assert count==n and not ws.read(1)
    Path(credit).write_text(" ".join(str(c//m) for c,m in zip(logs,mass))+"\n")


if __name__=="__main__":
    {"export":export,"restore":restore}[argv[1]](*argv[2:])
