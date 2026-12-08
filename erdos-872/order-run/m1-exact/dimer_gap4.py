"""Replay the directed, all-rank single-pivot c=.61 sparse-dimer sign."""

from gzip import decompress
from pathlib import Path
from subprocess import check_call
from sys import argv
from tempfile import TemporaryDirectory

from dimer_sign_inputs import main as inputs
from dimer_sign_row import L, check


if __name__=="__main__":
    here=Path(__file__).resolve().parent
    sub=int(argv[1]) if len(argv)>1 else 256
    with TemporaryDirectory() as t:
        t=Path(t);policy=t/"policy.txt";cells=t/"cells.txt";cost=t/"cost.txt";exe=t/"certificate"
        policy.write_bytes(decompress((here/"dimer_gap4_policy.txt.gz").read_bytes()))
        inputs(policy,4096,1024,32,cells)
        check_call(["g++","-std=c++20","-O3","-Wall","-Wextra","-Werror",str(here/"dimer_sign.cpp"),"-o",str(exe)])
        with cost.open("w") as out:
            check_call([str(exe),str(policy),str(cells),str(sub),"12"],stdout=out)
        r=check(policy,cost,True)
        assert r>0
        print("directed log surplus",f"{r}/{L}")
        print("pressure >=",f"{2*L+2*r}/{L}","> 2")
