from gzip import compress
import json
from os import environ
from pathlib import Path
from shutil import copyfileobj
from subprocess import check_call,check_output
from sys import argv
from tempfile import TemporaryDirectory


HERE=Path(__file__).resolve().parent
TAIL={5:(28,28,28,32,80),6:(14,14,14,14,24,48),7:(8,8,8,8,8,16,32)}


def make(mode,out):
    assert mode in ("relative","banked","uniform90")
    env={**environ,"M1_HIGH_REFINE":"3","M1_TAIL_BANKS":"1"}
    for k in ("M1_PROFILE_PART","M1_HIGH_FINE_SHAPES","M1_HIGH_CLIP_LARGEST"):env.pop(k,None)
    if mode!="relative":env["M1_HIGH_FINE_SHAPES"]="1"
    c=".9" if mode=="uniform90" else ".601"
    with TemporaryDirectory() as tmp:
        w=Path(tmp)
        def build(src,bin):check_call(["g++","-std=c++20","-O3","-Wall","-Wextra","-Werror","-fopenmp",HERE/src,"-o",w/bin])
        def write(name,cmd):
            with (w/name).open("w") as f:check_call(cmd,stdout=f,env=env)
        def tab(name,nz,d,maximum):write(name,["python3",HERE/"reverse_upper_tables.py",c,str(d),str(nz),str(maximum)])
        build("reverse_upper_cells.cpp","cells");build("upper_high.cpp","hi")
        for r,gr in [(3,(128,128,192,1)),(4,(32,32,40,96))]:
            tab("tab",gr[r-1],2048,5);write(str(r),[w/"cells",w/"tab",str(r),*map(str,gr),"rel"])
        with (w/"roots").open("wb") as f:
            f.write(b"7077888\n")
            for r in (3,4):
                with (w/str(r)).open("rb") as g:next(g);copyfileobj(g,f)
        if mode=="uniform90":(w/"prof").write_text("1\n0 0 0 1000000000\n")
        else:write("prof",["python3",HERE/"upper_high_profile.py","inputs"])
        extra=[]
        if mode=="banked":
            write("axes",["python3",HERE/"upper_high_profile.py","axes"]);extra=[w/"axes"]
        write("rows",[w/"hi",w/"roots",w/"prof","typed","rel",*extra])
        if mode=="uniform90":
            out.write_bytes(compress((w/"rows").read_bytes(),mtime=0));return
        check_call(["python3",HERE/"upper_high_profile.py",".601",w/"rows",w/"json"],env=env)
        chart=json.loads((w/"json").read_text())
        if mode=="banked":
            build("rank_tail_upper.cpp","tail");chart["tail"]={}
            for r,gr in TAIL.items():
                tab("tab",gr[-1],1024,r+1)
                val=check_output([w/"tail",w/"tab",*map(str,gr)],env=env,text=True)
                chart["tail"][f"exact{r}"]=list(map(int,val.split()))
        out.write_bytes(compress(json.dumps(chart,sort_keys=True,separators=(",",":")).encode(),mtime=0))


if __name__=="__main__":make(argv[1],Path(argv[2]))
