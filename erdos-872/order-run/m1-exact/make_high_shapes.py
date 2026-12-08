from gzip import compress,decompress
from pathlib import Path
from shutil import copyfileobj
from subprocess import check_call
from sys import argv
from tempfile import TemporaryDirectory

from jensen_cells import jensen
from quad_sign_inputs import build


def make(mode,out):
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as d:
        w=Path(d);pol=w/"p";both=w/"both";prof=w/"profiles";rows=w/"rows";chart=w/"chart";hi=w/"hi"
        if mode=="native":
            pol.write_bytes(decompress((here/"multi_602_quad_policy.txt.gz").read_bytes()))
            raw=w/"raw";jensen(pol,raw,".601",128,32,4,288,48,12,upper=True)
            build(pol,".601",raw,raw,both,w/"unused",(32,12,8,8),(8,4,2,2),True,True)
        else:
            assert mode=="reverse";cells=w/"cells"
            check_call(["g++","-std=c++20","-O3",here/"reverse_upper_cells.cpp","-o",cells])
            src=[]
            for r,gr in [(3,[96,96,192,1]),(4,[28,28,40,96])]:
                tab=w/f"t{r}";raw=w/f"r{r}";src.append(raw)
                with tab.open("w") as f:
                    check_call(["python3",here/"reverse_upper_tables.py",".601","2048",str(gr[r-1])],stdout=f)
                with raw.open("w") as f:check_call([cells,tab,str(r),*map(str,gr)],stdout=f)
            with both.open("wb") as f:
                f.write(f"{96*96*192+28*28*40*96}\n".encode())
                for raw in src:
                    with raw.open("rb") as g:next(g);copyfileobj(g,f)
        with prof.open("w") as f:check_call(["python3",here/"upper_high_profile.py","inputs"],stdout=f)
        check_call(["g++","-std=c++20","-O3","-fopenmp","-DM1_STANDARD_HIGH_ROUNDING",here/"upper_high.cpp","-o",hi])
        with rows.open("w") as f:check_call([hi,both,prof,"typed"],stdout=f)
        check_call(["python3",here/"upper_high_profile.py",".601",rows,chart])
        out.write_bytes(compress(chart.read_bytes(),mtime=0))


if __name__=="__main__":make(argv[1],Path(argv[2]))
