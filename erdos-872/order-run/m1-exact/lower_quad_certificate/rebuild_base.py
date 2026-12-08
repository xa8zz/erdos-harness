from gzip import decompress
from hashlib import sha256
from pathlib import Path
from sys import argv

from allroot_aggregate import aggregate as group_all
from jensen_cells import jensen
from quad_sign_inputs import build
from root_shade import shade
from trimer_aggregate import aggregate as group_three


def digest(path):
    with path.open("rb") as f:
        h=sha256()
        for b in iter(lambda:f.read(1024*1024),b""):
            h.update(b)
        return h.hexdigest()


def rebuild(policy, out):
    out.mkdir(exist_ok=True,parents=True)
    p,tri,trig,raw,old,body,bonus=(out/x for x in ("baseline.policy","tri.raw","tri.body","baseline.raw","baseline.fine","baseline.body","baseline.bonus"))
    code=decompress(policy.read_bytes())
    assert sha256(code).hexdigest()=="81d4ca4fcfadb47d54d9c14b4cce982d2f7682af116af46384c6d3b891a3a7ab"
    p.write_bytes(code)
    jensen(p,tri,".602",4096,1024,32,288,48,12)
    group_three(tri,trig,3072,768,16,96,16,6)
    build(p,".602",tri,trig,raw,out/"unused.body",(48,16,16,16),(16,6,4,4),tight=True)
    shade(raw,old,bonus,1.)
    group_all(old,body,3072,768,16,96,16,6,16,6,4,4)
    expected={
        raw:"4ace4f4ef256389544ab201017472927fb636c8854c8d1aceda126e5f0b53ecc",
        old:"c3317dd8f05a7aef77d89cbe37e33f972f17fe49d91b3a91d40d493f74517a1c",
        body:"bc003d112937a957461abd12aa10770970daf3941f3af8468063bd6457022b51",
        bonus:"99f76596a0166fc145bb42f29e8fb7c8d73ef37596a826f243d62207162986b7",
    }
    for file, want in expected.items():
        assert digest(file)==want,file
        print(want,file)


if __name__=="__main__":
    rebuild(*map(Path,argv[1:]))
