"""Replay banked logarithmic/reciprocal multi-axis path pressure."""

from gzip import decompress
from hashlib import sha256
from pathlib import Path
from subprocess import check_call
from sys import argv
from tempfile import TemporaryDirectory

from dimer_sign_row import L, check
from multi_sign_inputs import inputs


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    c = argv[1] if len(argv) > 1 else ".605"
    pg, dg, ag, sub, bands, B = (
        list(map(int, argv[2:])) if len(argv) > 2 else [1024, 256, 8, 64, 8, 2])
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        policy, cells, cost, exe = [path/p for p in ["p", "cells", "cost", "sign"]]
        p = decompress((here/"multi_605_policy.txt.gz").read_bytes())
        assert sha256(p).hexdigest() == "e7778d116d7bcc13c27040f2747f2e396889a62e927307b3d523cc30a91d1a91"
        policy.write_bytes(p)
        inputs(policy, pg, dg, ag, cells, c)
        check_call(["g++", "-O3", "-std=c++20", "-Wall", "-Wextra", "-Werror",
                    str(here/"multi_sign.cpp"), "-o", str(exe)])
        with cost.open("w") as out:
            check_call([str(exe), str(policy), str(cells), str(sub), str(bands), str(B)], stdout=out)
        r = check(policy, cost, True)
        print(f"c={c} directed banked multi-axis log surplus {r}/{L}")
        print(f"all exterior subsets, rank 1+2 static pressure >= {2*L+2*r}/{L}")
