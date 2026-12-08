from fractions import Fraction as F
from gzip import compress,decompress
from hashlib import sha256
import json
from os import environ
from pathlib import Path
from subprocess import check_call
from sys import argv
from tempfile import TemporaryDirectory

from make_clipped_high import make as clipped
from make_refined_shapes import HERE,TAIL,make as refined
from replay_clipped77 import C,CHART
from upper_high_profile import encode,profiles


def join(out,raw,uniform,tails):
    x=json.loads(decompress(raw.read_bytes()));u=decompress(uniform.read_bytes()).decode().splitlines()
    assert F(x["c"])==F(C) and x["refine"]==5 and set(x["rows"])==set(map(encode,profiles(5)))
    n=len(x["types"]);types=[list(map(int,r.split())) for r in u[1:-1]]
    assert len(types)==int(u[0]) and all(0<=t[0]<6 for t in types)
    upper=list(map(int,u[-1].split()));assert len(upper)==len(types) and min(upper)>=0
    x["moment34"]=[sum(v for t,v in zip(types,upper) if t[0]==i) for i in range(6)]
    assert len(tails)==3
    x["tail"]={f"exact{r}":list(map(int,p.read_text().split())) for r,p in enumerate(tails,5)}
    assert all(len(v)==6 and min(v)>=0 for v in x["tail"].values())
    packed=compress(json.dumps(x,sort_keys=True,separators=(",",":")).encode(),mtime=0)
    assert sha256(packed).hexdigest()==CHART
    out.write_bytes(packed);print(n,len(x["rows"]),CHART)


def make(out):
    with TemporaryDirectory() as d:
        w=Path(d);h=w/"high";h.mkdir();raw=h/"rows.gz";uniform=w/"uniform.gz"
        clipped(C,raw);refined("uniform90",uniform)
        check_call(["g++","-std=c++20","-O3","-Wall","-Wextra","-Werror","-fopenmp",
                    HERE/"rank_tail_upper.cpp","-o",w/"tail"])
        env={**environ,"M1_TAIL_BANKS":"1"};ps=[]
        for r,gr in TAIL.items():
            with (w/"tab").open("w") as f:
                check_call(["python3",HERE/"reverse_upper_tables.py",C,"1024",str(gr[-1]),str(r+1)],stdout=f,env=env)
            p=w/f"rank{r}";ps.append(p)
            with p.open("w") as f:check_call([w/"tail",w/"tab",*map(str,gr)],stdout=f,env=env)
        join(out,raw,uniform,ps)


if __name__=="__main__":
    if len(argv)==2:make(Path(argv[1]))
    else:join(Path(argv[1]),Path(argv[2]),Path(argv[3]),list(map(Path,argv[4:])))
