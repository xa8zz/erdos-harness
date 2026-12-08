from fractions import Fraction as F
from gzip import decompress
from os import environ
from pathlib import Path
from subprocess import check_call,check_output
from sys import argv
from tempfile import TemporaryDirectory

from jensen_cells import jensen


def replay(c,mode):
    here=Path(__file__).resolve().parent;delta=F(".601")-F(c);assert 0<=delta<F(1,100)
    assert mode in ("native","reverse","relative","banked","banked-fine")
    large=mode in ("relative","banked","banked-fine")
    with TemporaryDirectory() as d:
        w=Path(d);pol=w/"p";raw=w/"raw";inp=w/"input";upper=w/"upper";shape=w/"shape"
        pol.write_bytes(decompress((here/"multi_602_quad_policy.txt.gz").read_bytes()))
        jensen(pol,raw,".601",*(8192,2048,64) if large else (4096,1024,32),24,4,2,upper=True)
        for rel in ("v2/highrows-v2.json","v3/highrows-v3-prime-fine.json","tail3/rank-ge5-rows.json"):
            out=w/rel;out.parent.mkdir(exist_ok=True)
            out.write_bytes(check_output(["git","show",f"5febc45:erdos-872/order-run/m2-upper/quotient_chart/{rel}"],cwd=here))
        shape.write_bytes(decompress((here/f"highshapes-{mode.removesuffix('-fine')}.json.gz").read_bytes()))
        geo=[(3072,512,16),(768,128,4),(256,32,2)] if mode=="native" else [(4096,1024,16),(1024,256,4),(256,64,2)]
        if large:geo=[(6144,1024,24),(2048,256,6),(512,64,2)]
        if mode=="banked-fine":geo=[(8192,1280,24),(2560,320,6),(640,80,2)]
        grids=[",".join(map(str,(*g,1,1,1,1,1,1,1))) for g in geo]
        tail="5" if mode.startswith("banked") else "4" if large else "0"
        check_call(["python3",here/"upper_blocks_inputs.py",raw,inp,"2",*grids,w,".601",shape],
                   env={**environ,"M1_UPPER_PRIME_POWER":".69","M1_FINE_TAIL_SINGLETON":tail,
                        "M1_UPPER_MELLIN_DELTA":str(delta),"M1_EXTRA_MELLIN_DELTAS":""})
        args=["-DM1_SHORT_UPPER_CELLS"] if mode!="native" else []
        check_call(["g++","-std=c++20","-O3","-Wall","-Wextra","-Werror","-fopenmp",*args,here/"upper_blocks.cpp","-o",upper])
        runenv={**environ,"M1_WITNESS_STEPS":"10"} if large else environ
        result=check_output([upper,inp],text=True,env=runenv);print("c =",c,result,end="");q=F(result.split()[-1])
        if F(c)<=F(".60048") or mode.startswith("banked"):assert q<2
        return q


if __name__=="__main__":replay(argv[1] if len(argv)>1 else ".60048",argv[2] if len(argv)>2 else "native")
