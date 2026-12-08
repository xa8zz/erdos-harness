import argparse
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from spacing import Q, WS, Transfer


def frequency(base):
    main,_=Transfer(base,'spacing',4).cw()
    data=((F(99,100),F(131,5000),main),(F(101,100),F(53,2000),main),
          (F(9,10),F(1,50),F(2)),(F(11,10),F(3,100),F(2)))
    for z,cutoff,target in data:
        _,tilted=Transfer(base,'spacing',4,z).cw()
        n,d=cutoff.numerator,cutoff.denominator
        assert tilted**d < target**d*z**n
        print('frequency',z,cutoff,'tilted upper=',tilted,'raw benchmark lower=',target,
              'tail exponent upper=',float(tilted)*float(z)**(-float(cutoff)))


def gap(base,k,length,trial):
    size=len(base)//2
    A=base[:size,:size]
    B=base[:size,size:]
    C=base[size:,:size]
    # At a trial root pressure, eliminate the prime-run counter to obtain
    # the dimer-to-dimer return sum over k through length intervening primes.
    prime=A.astype(float)/(Q*float(trial))
    ret=B.astype(float)/(Q*float(trial))
    K=np.zeros_like(prime)
    for j in range(1,length+1):
        if j>=k:
            K+=ret
        ret=prime@ret
    H=(C.astype(float)/(Q*float(trial)))@K
    x=np.ones(size)
    for _ in range(40):
        x=H@x
        x/=x.max()
    y=np.rint(x*WS).astype('int64').astype(object)
    ai,bi,ci=(v.astype(object) for v in (A,B,C))
    den,num=trial.denominator,trial.numerator
    z=np.zeros(size,dtype=object)
    stop=bi@y
    # Exact lower-pressure witness: floor every eliminated prime row against
    # the rational trial inequality, then verify the remaining dimer rows.
    for j in range(length,0,-1):
        z=(den*(ai@z+(stop if j>=k else 0)))//(Q*num)
    cyc=ci@z
    idx=[i for i,val in enumerate(y) if val]
    # Dimer-return CW lower ratio at trial pressure (all prime rows already pass).
    lower=min(F(den*cyc[i],(Q*num)*y[i]) for i in idx)
    return lower


def main():
    p=argparse.ArgumentParser()
    p.add_argument("matrix",type=Path)
    a=p.parse_args()
    base=np.loadtxt(a.matrix,dtype=np.int64)
    frequency(base)
    for n in (48,64,80,96,104,112,120,128,136,144,152,160,176,192):
        trial=F(200001,100000)
        v=gap(base,4,n,trial)
        print('prime gaps [4,%d]'%n,'trial',trial,'return ratio',v,float(v),'PASS' if v>=1 else 'uncertified',flush=True)
        if v>=1:
            # Tighten the smallest gap cap that this trial verifies.
            for m in range(n-16,n):
                r=gap(base,4,m,trial)
                print('prime gaps [4,%d]'%m,'trial',trial,'return ratio',r,float(r),
                      'PASS' if r>=1 else 'uncertified',flush=True)
            break


if __name__=='__main__':
    main()
