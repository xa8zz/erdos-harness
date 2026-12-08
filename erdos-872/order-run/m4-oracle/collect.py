import csv
from itertools import product
from pathlib import Path
import subprocess
import sys


HDR = "n,P,S,starter,prefix,length,first_P,first_S,interior_P,protected_composite_slots,seconds"
BASE_S = ["topkill", "divkill", "prime", "presweep_1_49"]
BASE_P = ["burnsq"]


def real(exe, n, ps, ss, starts):
    res = subprocess.run([exe, str(n), ",".join(ps), ",".join(ss), starts], check=True)
    return res.returncode


def pscan():
    out = {"burn", "burnsq"}
    for scope, source, power in product(["t", "i1", "u0", "u1", "u5", "a"], "ut", [1, 1.5, 2, 3, 5]):
        out.add(f"p-{scope}-{source}-{power}-0-1")
    for scope, pen, comp in product(["u0", "u3", "a"], [0, .1, 1], [.25, 1, 4]):
        out.add(f"p-{scope}-u-2-{pen}-{comp}")
    return sorted(out)


def sscan():
    out = set(BASE_S+["maxdeg", "root", "hybrid"])
    for scope, power, offset in product("tma", [0, .5, 1, 2, 4], [1, 4]):
        out.add(f"w-{scope}-{power}-{offset}-0-0")
    for scope, root, bias in product("tm", [0, 1, 4], [.5, 1, 2]):
        out.add(f"w-{scope}-1-1-{root}-{bias}")
    for k in [1, 3, 10, 30, 100]:
        for base in ["w-t-0-1-0-0", "w-m-1-1-0-0"]:
            out.add(f"{base}-{k}")
    return sorted(out)


def bins(exe, variant, time_cap):
    print("M,model,spec,exact_small,shape,"+("size,loose,L_P,L_S,nodes" if variant=="values" else "starter,move,multiplicity,forced_length"), flush=True)
    settings = []
    for m in range(1,11):
        for bv in [[1]*m,[2]+[1]*(m-1),[2]*m]:
            if bv == [2]*m and m > 6:
                continue
            a = (str(m),"labels",":".join(map(str,bv)),"0")
            if a not in settings:
                settings.append(a)
    for n in [20, 60, 120, 200, 300, 500, 1000, 10000]:
        for m in [2,3,4,6,12,32]:
            for small in ([0, 5, n] if n<=200 else [0,5]):
                settings.append((str(m),"real",str(n),str(small)))
    for a in settings:
        for shape in ("powers","sf") if a[1]=="labels" else ("powers",):
            try:
                v=subprocess.run([exe,*a,shape,variant],capture_output=True,text=True,timeout=time_cap)
            except subprocess.TimeoutExpired:
                print("unsolved (time)",*a,shape,file=sys.stderr); continue
            if v.returncode:
                print("unsolved:",v.stderr.strip(),*a,shape,file=sys.stderr); continue
            print(v.stdout,end="",flush=True)


if __name__=="__main__":
    mode,exe,*args=sys.argv[1:]
    if mode=="bins":
        bins(exe,args[0],float(args[1]))
    else:
        n=int(args[0]);starts=args[1]
        print(HDR,flush=True)
        if mode=="P":
            real(exe,n,pscan(),["topkill"],starts)
        elif mode=="S":
            real(exe,n,BASE_P,sscan(),starts)
        elif mode=="matrix":
            real(exe,n,args[2].split(","),args[3].split(","),starts)
        else:
            raise SystemExit("mode must be P, S, matrix or bins")
