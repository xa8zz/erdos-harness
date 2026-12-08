"""Directed four-rank Gibbs witness with native Jensen cells and atom tags."""

from gzip import decompress
from hashlib import sha256
from pathlib import Path
from subprocess import check_call
from sys import argv
from tempfile import TemporaryDirectory

from allroot_aggregate import aggregate as group_all
from jensen_cells import jensen
from quad_sign_inputs import build
from root_shade import shade
from trimer_aggregate import aggregate as group_three
from trimer_rows import check


if __name__=="__main__":
    here=Path(__file__).resolve().parent
    c=argv[1] if len(argv)>1 else ".602"
    sub,bands,tags,cut=list(map(int,argv[2:])) if len(argv)>2 else (192,9,4096,72)
    with TemporaryDirectory() as work:
        names="p f3 g3 f4 g4 tilted bonus body tag out".split()
        p,f3,g3,f4,g4,tilted,bonus,body,exe,out=[Path(work)/i for i in names]
        q=decompress((here/"multi_602_quad_policy.txt.gz").read_bytes())
        assert sha256(q).hexdigest()=="81d4ca4fcfadb47d54d9c14b4cce982d2f7682af116af46384c6d3b891a3a7ab"
        p.write_bytes(q)
        jensen(p,f3,c,4096,1024,32,288,48,12)
        group_three(f3,g3,3072,768,16,96,16,6)
        build(p,c,f3,g3,f4,g4,(48,16,16,16),(16,6,4,4),True)
        shade(f4,tilted,bonus,1.)
        group_all(tilted,body,3072,768,16,96,16,6,16,6,4,4)
        check_call(["g++","-std=c++20","-O3","-Wall","-Wextra","-Werror",str(here/"tagcdf.cpp"),"-o",str(exe)])
        with out.open("w") as f:
            check_call([str(exe),str(p),str(body),str(sub),str(bands),"2",str(tilted),str(tags),str(cut)],stdout=f)
        print("c =",c)
        check(p,out,True,bonus)
