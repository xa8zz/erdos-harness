from fractions import Fraction as F
from pathlib import Path
from subprocess import check_call, check_output
from sys import argv, path
from tempfile import TemporaryDirectory


def main(directory):
    directory = Path(directory).resolve()
    path.insert(0,str(directory))
    from all_rank_drift import Q,ceil,power_interval
    source = (directory/"all_rank_drift.cpp").read_text()
    d,s = 128,20
    cases = ((F(199,500),4,3716364606042,F(67,50),17),
             (F(397,500),2,1566225782594,F(67,50),17),
             (F(397,500),3,2375806003802,F(44,25),18))
    assert cases[0][0] == 1-F(301,500)
    assert cases[1][0] == 1-F(301,500)+F(2,5)*F(99,100)
    with TemporaryDirectory() as tmp:
        for p,target,expected,power,pad in cases:
            # The endpoint tests finiteness (<4); only the bulk must contract (<2).
            old = "assert(result < 2 * Q);"
            assert source.count(old) == 1
            cpp = Path(tmp)/"check.cpp"
            cpp.write_text(source.replace(old, f"assert(result < {target} * Q);")
                           .replace("mul(17 * Q, poly[i])",f"mul({pad} * Q, poly[i])")
                           .replace("10 * scale <= 17 * Q",f"10 * scale <= {pad} * Q"))
            exe = str(Path(tmp)/"check")
            check_call(["g++","-std=c++20","-O3",str(cpp),"-o",exe])
            data = [d,s,3,ceil(power*Q)]
            data.extend(power_interval(F(k,k+1),F(1))[1] for k in range(1,4097))
            u = [power_interval(F(i,d),p) for i in range(d+1)]
            for i in range(d):
                den = power_interval(1+F(i,d),p)[0]
                data.append(ceil(Q*power*F(u[i+1][1]-u[i][0],den)/p))
            for i in range(d,(s+1)*d):
                data.append(ceil(power*power_interval(F(i,d+i),p)[1]/i))
            printed = check_output([exe],input=" ".join(map(str,data)),text=True)
            assert printed.strip() == f"3 full-rank upper {expected}/{Q}"
            print("p",p,"scale",power,"unhalved own-mask moment upper",F(expected,Q))


if __name__=="__main__":
    main(argv[1])
