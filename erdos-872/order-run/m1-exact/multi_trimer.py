"""Directed all-mask multiaxis certificate on prime/dimer/trimer paths."""

from gzip import decompress
from hashlib import sha256
from pathlib import Path
from subprocess import check_call
from sys import argv
from tempfile import TemporaryDirectory

from multi_sign_inputs import inputs
from trimer_aggregate import aggregate
from trimer_rows import check
from trimer_sign_inputs import add_trimers


if __name__=="__main__":
    here=Path(__file__).resolve().parent
    c=argv[1] if len(argv)>1 else ".603"
    sub=int(argv[2]) if len(argv)>2 else 128
    with TemporaryDirectory() as d:
        p,f,g,e,o=[Path(d)/x for x in ["policy","fine","coarse","sign","cost"]]
        data=decompress((here/"multi_603_trimer_policy.txt.gz").read_bytes())
        assert sha256(data).hexdigest()=="d0e7cb4102ed198dd1e2810892d4ab8caa0cc172b7fbe8e9bd0ec15858201314"
        p.write_bytes(data)
        inputs(p,4096,1024,32,f,c)
        add_trimers(p,f,c,288,48,12)
        aggregate(f,g,2048,512,12,48,12,4)
        check_call(["g++","-std=c++20","-O3","-Wall","-Wextra","-Werror",str(here/"multi_sign.cpp"),"-o",str(e)])
        with o.open("w") as out:check_call([str(e),str(p),str(g),str(sub),"9","2",str(f)],stdout=out)
        print("c =",c)
        check(p,o)
