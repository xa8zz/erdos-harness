from fractions import Fraction as F
from os import environ
from pathlib import Path
from subprocess import check_call
from tempfile import TemporaryDirectory


def check():
    here=Path(__file__).resolve().parent
    tests=cells=split=0
    with TemporaryDirectory() as d:
        p=Path(d)
        check_call(["g++","-O2","-std=c++20",here/"reverse_upper_cells.cpp","-o",p/"cells"])
        for r,gr in ((3,(13,9,16,1)),(4,(6,5,4,8))):
            with (p/"tab").open("w") as f:check_call(["python3",here/"reverse_upper_tables.py",".6015625","96",str(gr[r-1])],stdout=f)
            with (p/"out").open("w") as f:
                check_call([p/"cells",p/"tab",str(r),*map(str,gr),"rel"],stdout=f,env={**environ,"M1_HIGH_CLIP_LARGEST":"1"})
            with (p/"out").open() as f:
                n=int(next(f))
                for i,line in enumerate(f):
                    z=list(map(int,line.split()));m=z[11];bm=z[-6:];cells+=1
                    assert all(0<=v<=m for v in bm) and sum(bm)>=m
                    split+=any(0<v<m for v in bm)
                    ii=i;j=[]
                    for nn in gr[:r]:j.append(ii%nn);ii//=nn
                    for pivot in range(2**(r-1)+1):
                        q=F(1,2) if pivot==2**(r-1) else F((pivot>>(r-2))&1)
                        t=1+F(j[r-1]+q,gr[r-1])
                        for k in range(r-2,0,-1):
                            q=F(1,2) if pivot==2**(r-1) else F((pivot>>(k-1))&1)
                            t=2+F(j[k]+q,gr[k])*(t-1)
                        l0,h0=F(j[0],gr[0]),F(j[0]+1,gr[0])
                        for k in range(6):
                            lo=max(l0,(F(12,k+1)-2)/(t-1))
                            hi=min(h0,(F(12,k)-2)/(t-1)) if k else h0
                            assert m*max(F(0),hi-lo)*gr[0]<=bm[k]
                            tests+=1
                assert i+1==n
    print("primitive cells",cells,"split",split,"conditional slab checks",tests)


if __name__=="__main__":check()
