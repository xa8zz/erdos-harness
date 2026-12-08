from fractions import Fraction as F
from gzip import compress,decompress
import json
from pathlib import Path
from sys import argv


def lift(source,uniform,target,tailfiles,out):
    x=json.loads(decompress(source.read_bytes()))
    rows=decompress(uniform.read_bytes()).decode().splitlines()
    n=int(rows[0]);assert n==len(x["types"]) and len(rows)==n+2
    assert [list(map(int,s.split())) for s in rows[1:n+1]]==x["types"]
    upper=list(map(int,rows[-1].split()));assert len(upper)==n
    x["moment34"]=[sum(v for t,v in zip(x["types"],upper) if t[0]==g) for g in range(6)]
    theta=(F(target)-F(x["c"]))/(F(".9")-F(x["c"]));assert 0<=theta<1
    def cap(v,h):
        if not v or h<=v:return min(v,h)
        k=max(0,h.bit_length()-v.bit_length());k+=h>(v<<k)
        d=1-theta*F(7*k,10);return min(h,(-(-v//d)) if d>0 else h)
    x["rows"]={q:[cap(v,h) for v,h in zip(row,upper)] for q,row in x["rows"].items()}
    x["c"]=str(F(target));x["tail"]={f"exact{r}":list(map(int,p.read_text().split())) for r,p in enumerate(tailfiles,5)}
    assert len(tailfiles)==3 and all(len(s)==6 for s in x["tail"].values())
    out.write_bytes(compress(json.dumps(x,sort_keys=True,separators=(",",":")).encode(),mtime=0))


if __name__=="__main__":
    lift(Path(argv[1]),Path(argv[2]),argv[3],list(map(Path,argv[4:7])),Path(argv[7]))
