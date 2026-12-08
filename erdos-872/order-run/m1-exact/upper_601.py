from fractions import Fraction as F
from gzip import decompress
from os import environ
from pathlib import Path
from subprocess import check_call,check_output
from sys import argv
from tempfile import TemporaryDirectory

from jensen_cells import jensen


def replay(mode):
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as d:
        work=Path(d)
        p,fine,inp,exe=[work/i for i in ("policy","fine","in","upper")]
        p.write_bytes(decompress((here/"multi_602_quad_policy.txt.gz").read_bytes()))
        jensen(p,fine,".601",4096,1024,32,24,4,2,upper=True)
        if mode=="full":
            source="erdos-872/order-run/m2-upper/quotient_chart"
            for rel in ("v2/highrows-v2.json","v3/highrows-v3-prime-fine.json","tail3/rank-ge5-rows.json"):
                out=work/rel;out.parent.mkdir(exist_ok=True)
                out.write_bytes(check_output(["git","show",f"5febc45:{source}/{rel}"],cwd=here))
            geo=[(2048,480,12),(480,120,4),(192,32,2)]
            extra=[str(work),".601"];pw=".69"
        else:
            assert mode=="pair"
            geo=[(1792,320,14),(320,80,4),(128,24,2)]
            extra=[];pw=str(1/3)
        grids=[",".join(map(str,(*g,1,1,1,1,1,1,1))) for g in geo]
        check_call(["python3",here/"upper_blocks_inputs.py",fine,inp,"2",*grids,*extra],
                   env={**environ,"M1_UPPER_PRIME_POWER":pw,"M1_UPPER_MELLIN_DELTA":"0"})
        check_call(["g++","-O3","-std=c++20","-Wall","-Wextra","-Werror","-fopenmp",here/"upper_blocks.cpp","-o",exe])
        out=check_output([exe,inp],text=True);print(out,end="")
        r=F(out.split()[-1])
        if mode=="full":
            assert r<=F(2004417746,10**9)
            r0=F(13457427570007428899886731596721,6733334164840202402000000000000)
            rr=(763*r0+237*r)/1000
            print("all-rank upper at .600237:",rr,float(rr));assert rr<2
        else:assert r<F(19922,10000)


if __name__=="__main__":replay(argv[1] if len(argv)>1 else "full")
