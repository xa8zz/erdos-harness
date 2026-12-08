from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call, check_output
from sys import argv, path
from tempfile import TemporaryDirectory


def main(directory):
    directory=Path(directory).resolve()
    path.insert(0,str(directory))
    from all_rank_drift import Q,ceil,power_interval
    p=F(399,500)
    scale=F(397,250)
    assert p == 1-F(301,500)+F(2,5) and scale**3>4
    d,s=128,20
    data=[d,s,3,ceil(scale*Q)]
    data.extend(power_interval(F(k,k+1),F(1))[1] for k in range(1,4097))
    bounds=[power_interval(F(i,d),p) for i in range(d+1)]
    for i in range(d):
        low=power_interval(1+F(i,d),p)[0]
        data.append(ceil(Q*scale*F(bounds[i+1][1]-bounds[i][0],low)/p))
    for i in range(d,(s+1)*d):
        data.append(ceil(scale*power_interval(F(i,d+i),p)[1]/i))
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/"check")
        check_call(["g++","-std=c++20","-O3",str(directory/"all_rank_drift.cpp"),"-o",exe])
        result=check_output([exe],input=" ".join(map(str,data)),text=True)
    assert result.strip()=="3 full-rank upper 1974663546951/1000000000000"
    print("A=(397/250)^(5/2); c<=301/500; unhalved upper 1974663546951/10^12")


if __name__=="__main__":
    main(argv[1])
