import argparse
import csv
from fractions import Fraction
from pathlib import Path

import numpy as np

Q = 10**10
WS = 1 << 46


class Transfer:
    def __init__(self, base, mode="spacing", parameter=0, dimer_activity=Fraction(1), dd_activity=Fraction(1)):
        self.n = len(base) // 2
        self.edges = []
        if mode == "spacing":
            if parameter:
                types = (1,) + (0,) * parameter
                arrows = [(0, 1), (parameter, parameter), (parameter, 0)]
                arrows += [(i, i + 1) for i in range(1, parameter)]
            else:
                types, arrows = (0, 1), [(a, b) for a in range(2) for b in range(2)]
        elif mode == "burst":
            types = (0,) + (1,) * parameter
            arrows = [(0, 0), (0, 1)] + [(i, 0) for i in range(1, parameter + 1)]
            arrows += [(i, i + 1) for i in range(1, parameter)]
        else:
            raise ValueError(mode)
        n = self.n
        full = {(a,b):base[n*a:n*(a+1),n*b:n*(b+1)] for a in range(2) for b in range(2)}
        self.exact = {k:v.astype(object) for k,v in full.items()}
        self.floating = {k:v.astype(float)/Q for k,v in full.items()}
        self.types = types
        for x,y in arrows:
            a,b=types[x],types[y]
            factor = dimer_activity if a else Fraction(1)
            if a == b == 1:
                factor *= dd_activity
            self.edges.append((x,y,a,b,factor))

    def mv_float(self, f):
        z = np.zeros_like(f)
        for x,y,a,b,c in self.edges:
            z[x] += float(c)*(self.floating[a,b]@f[y])
        return z

    def cw(self):
        f = np.ones((len(self.types),self.n))
        for _ in range(70):
            z = self.mv_float(f)
            f = z / np.max(z)
        lo = np.rint(f*WS).astype('int64').astype(object)
        hi = np.maximum(lo,1)
        return self.cw_integer(lo, False), self.cw_integer(hi, True)

    def cw_integer(self, f, upper):
        denom = 1
        for *_,c in self.edges:
            from math import lcm
            denom = lcm(denom,c.denominator)
        z = np.zeros(f.shape, dtype=object)
        for x,y,a,b,c in self.edges:
            z[x] += (denom*c.numerator//c.denominator)*(self.exact[a,b]@f[y])
        ratios = (Fraction(zi,Fi*denom*Q) for zi,Fi in zip(z.flat,f.flat) if Fi)
        return (max if upper else min)(ratios)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("matrix",type=Path)
    p.add_argument("--csv",type=Path)
    a=p.parse_args()
    M=np.loadtxt(a.matrix,dtype=np.int64)
    assert M.ndim==2 and M.shape[0]==M.shape[1] and M.shape[0]%2==0 and np.min(M)>=0
    bands = []
    def calc(mode,parameter,z=Fraction(1),dd=Fraction(1)):
        lb,ub=Transfer(M,mode,parameter,z,dd).cw()
        print(mode,parameter,str(z),str(dd),f"{float(lb):.9f} .. {float(ub):.9f}",
              "ABOVE" if lb>2 else "BELOW minorant only" if ub<2 else "STRADDLES",flush=True)
        bands.append((mode,parameter,z,dd,lb,ub))
        return (lb,ub)
    for k in range(6):
        calc("spacing",k)
    for k in range(1,8):
        calc("burst",k)
    for pct in (25,50,75,80,85,90,95,97,99):
        calc("spacing",0,dd=Fraction(pct,100))
    for pct in (65,75,85,90,95,97,99,101,103,105,110,115,125,150):
        calc("spacing",0,z=Fraction(pct,100))
    if a.csv:
        with a.csv.open("w") as fh:
            writer=csv.writer(fh,lineterminator="\n")
            writer.writerow(("mode","parameter","dimer_activity","DD_activity","lower","upper","lower_display","upper_display"))
            writer.writerows((*r,float(r[-2]),float(r[-1])) for r in bands)


if __name__=="__main__":
    main()
