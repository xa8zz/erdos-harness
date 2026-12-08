from gzip import compress
import json
from os import environ
from pathlib import Path
from shutil import copyfileobj
from subprocess import check_call
from sys import argv


def make(c,out):
    w=out.resolve().parent;h=Path(__file__).resolve().parent
    env={**environ,"M1_HIGH_REFINE":"5","M1_HIGH_FINE_SHAPES":"1","M1_HIGH_CLIP_LARGEST":"1"}
    env.pop("M1_PROFILE_PART",None)
    def write(name,cmd):
        with (w/name).open("w") as f:check_call(cmd,env=env,stdout=f)
    for src,exe in (("reverse_upper_cells.cpp","cells"),("upper_high.cpp","hi")):
        check_call(["g++","-std=c++20","-O3","-march=native","-Wall","-Wextra","-Werror","-fopenmp",h/src,"-o",w/exe])
    count=0
    for r,gr in ((3,(192,192,256,1)),(4,(40,40,48,128))):
        write("tab",["python3",h/"reverse_upper_tables.py",c,"3072",str(gr[r-1])])
        write(str(r),[w/"cells",w/"tab",str(r),*map(str,gr),"rel"])
        with (w/str(r)).open("rb") as f:count+=int(f.readline())
    with (w/"both").open("wb") as f:
        f.write(f"{count}\n".encode())
        for r in (3,4):
            p=w/str(r)
            with p.open("rb") as g:next(g);copyfileobj(g,f)
            p.unlink()
    write("prof",["python3",h/"upper_high_profile.py","inputs"])
    write("axes",["python3",h/"upper_high_profile.py","axes"])
    write("rows",[w/"hi",w/"both",w/"prof","typed","rel",w/"axes"])
    check_call(["python3",h/"upper_high_profile.py",c,w/"rows",w/"json"],env=env)
    x=json.loads((w/"json").read_text());out.write_bytes(compress(json.dumps(x,sort_keys=True,separators=(",",":")).encode(),mtime=0))
    print(count,len(x["types"]),len(x["rows"]),out.stat().st_size)


if __name__=="__main__":make(argv[1],Path(argv[2]))
