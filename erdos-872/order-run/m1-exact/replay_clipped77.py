from fractions import Fraction as F
from gzip import decompress
from hashlib import sha256
import json
from os import environ
from pathlib import Path
from subprocess import check_call,check_output
from sys import argv
from tempfile import TemporaryDirectory

from jensen_cells import jensen
from lift_banked_profiles import lift
from make_refined_shapes import HERE


C=".6015625"
ROWS={
    "lift":("8192,1280,24 2560,320,6 640,80,2",".60116 .60112 .60109 .60106 .60104 .60102",
            "0be5d4fccdc775f6ff55489efe39098885e9692987667ea8cb0d5928fb862cb3"),
    "clip":("8192,1536,24 2560,384,6 640,96,2",".60122 .60118 .60114 .60110 .60107 .60104 .60102",
            "ac04161c28ad2aa51a676c471ca7a34baa80f083edc48c7a1d26202760b2ee74")}
RAW="e143678c0ce6a48888a827fe36ee9698b3016e5575f64ea65e95869e9feb50b1"
CHART="f33301a7e4c4c0e9549736d6170f7982f73a5509a29c026db0252cc4b40e1c79"


def prepare(w,mode):
    grids,cs,digest=ROWS[mode];cs=list(map(F,cs.split()))
    w.mkdir(parents=True,exist_ok=True);pol=w/"policy";raw=w/"low";inp=w/mode
    if not raw.exists():
        pol.write_bytes(decompress((HERE/"multi_602_quad_policy.txt.gz").read_bytes()))
        jensen(pol,raw,C,12288,3072,72,24,4,2,upper=True)
    assert sha256(raw.read_bytes()).hexdigest()==RAW
    for rel in ("v2/highrows-v2.json","v3/highrows-v3-prime-fine.json","tail3/rank-ge5-rows.json"):
        p=w/rel;p.parent.mkdir(exist_ok=True)
        p.write_bytes(check_output(["git","show",f"5febc45:erdos-872/order-run/m2-upper/quotient_chart/{rel}"],cwd=HERE))
    source=HERE/"highshapes-clipped77.json.gz";assert sha256(source.read_bytes()).hexdigest()==CHART
    if mode=="lift":
        x=json.loads(decompress(source.read_bytes()));files=[]
        for r in range(5,8):
            p=w/f"tail{r}";p.write_text(" ".join(map(str,x["tail"][f"exact{r}"])));files.append(p)
        source=w/"lift.gz";lift(HERE/"highshapes-banked.json.gz",HERE/"highshapes-banked-90.gz",C,files,source)
    chart=w/"chart";chart.write_bytes(decompress(source.read_bytes()))
    env={**environ,"M1_DIMER_GEOMETRY":"3072,72","M1_UPPER_PRIME_POWER":".69",
         "M1_FINE_TAIL_SINGLETON":"6","M1_UPPER_MELLIN_DELTA":str(F(C)-cs[0]),
         "M1_EXTRA_MELLIN_DELTAS":",".join(str(cs[0]-c) for c in cs[1:])}
    check_call(["python3",HERE/"upper_blocks_inputs.py",raw,inp,"2",*grids.split(),w,C,chart],env=env)
    assert sha256(inp.read_bytes()).hexdigest()==digest
    print(mode,"at",*map(str,cs),"input sha256",digest,flush=True);return inp


def replay(mode):
    with TemporaryDirectory() as tmp:
        w=Path(tmp);inp=prepare(w,mode);exe=w/"upper"
        check_call(["g++","-std=c++20","-O3","-march=native","-Wall","-Wextra","-Werror","-fopenmp",
                    "-DM1_SHORT_UPPER_CELLS",HERE/"upper_blocks.cpp","-o",exe])
        check_call([exe,inp],env={**environ,"M1_WITNESS_STEPS":"10"})


if __name__=="__main__":
    if len(argv)==3:prepare(Path(argv[2]),argv[1])
    else:replay(argv[1])
