"""Test a hypothetical extra survival penalty on every dimer, not on primes."""

from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from dimer_clone_wall import kernel, ratio


if __name__ == "__main__":
    p=ArgumentParser()
    p.add_argument("--fine",action="store_true")
    p.add_argument("--penalty",type=F,default=F(94,100))
    p.add_argument("--require",action="store_true")
    args=p.parse_args()
    g,m,a,b=(160,5,10,6) if args.fine else (112,4,8,5)
    with TemporaryDirectory() as td:
        exe=str(Path(td)/"dimer")
        run(["g++","-O3","-std=c++20",str(Path(__file__).with_name("dimer_clone_wall.cpp")),"-o",exe],
            check=True)
        M=kernel(F(61,100),g,m,a,b,exe)
    z=args.penalty
    D=[row if j<g else [v*z.numerator//z.denominator for v in row] for j,row in enumerate(M)]
    r,_=ratio(D)
    print("extra dimer survival",z,"exact lower ratio",r,f"= {float(r):.10f}",r>2)
    if args.require:assert r>2
