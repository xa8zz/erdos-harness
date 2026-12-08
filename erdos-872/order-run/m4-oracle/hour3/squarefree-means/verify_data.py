#!/usr/bin/env python3
from fractions import Fraction
from math import floor,log
from pathlib import Path
import argparse
import csv
import subprocess

from root import build
from primecount import build_large
from run import evaluate,descriptor
from check import raw_oracle


def uncompressed_arm_components(solver,core,p):
    remaining={q for q in core if p%q}
    means=[];temperatures=[]
    while remaining:
        q=remaining.pop();component=[q];work=[q]
        while work:
            q=work.pop()
            adjacent={v for v in remaining if q%v==0 or v%q==0}
            remaining-=adjacent
            component.extend(adjacent);work.extend(adjacent)
        component.sort()
        if len(component)<=12:
            _,_,temp,mean=raw_oracle(component)((1<<len(component))-1)
        else:
            n=len(component)
            data=f'{n} 0 0 0 0\n'+' '.join(map(str,component))+'\n'
            data+=str(n)+' '+' '.join(map(str,range(n)))+'\n'
            mean,temp,_=map(Fraction,subprocess.check_output([solver,'positions'],text=True,input=data).strip().split(','))
        means.append(mean);temperatures.append(temp)
    return sum(means),max(temperatures,default=0)


def verify(path,solver=None,max_core=512,primecount=None):
    with path.open() as f:
        rows=list(csv.DictReader(f))
    seen=set(); by_board={}
    replayed=0
    for r in rows:
        n,b,size,core,pendant,depth=map(int,(r[k] for k in ('N','B','size','core_size','pendant','depth')))
        assert (n,b) not in seen
        seen.add((n,b))
        v=Fraction(r['mean'])
        assert v==Fraction(r['temperature']) and 0<v<=Fraction(size,2)
        assert Fraction(r['mean_minus_pendant_quarter'])==v-Fraction(pendant,4)
        if r['regime']=='dynamic':
            assert n>1 and b==floor(log(log(n)))
        key=(n,max(1,b))
        if key in by_board:
            assert by_board[key]==(size,core,pendant,depth,v)
            continue
        by_board[key]=(size,core,pendant,depth,v)
        vertices,low,high,_,z=(build_large(n,b) if n>10_000_000 else build(n,b))
        assert (len(vertices),z,len(vertices)+z)==(core,pendant,size)
        if primecount and n>10_000_000:
            def pi(x):
                return int(subprocess.check_output([primecount,str(x)],text=True))
            assert pi(n)-pi(b)==z+len(low)+len(high)
        d=max(sum(x%p==0 for p in low+high) for x in vertices)
        assert depth==max(d,int(bool(z)))
        if solver and core<=max_core:
            out=evaluate(solver,n,b)
            assert Fraction(out['mean'])==v and Fraction(out['temperature'])==v
            replayed+=1
            print(f'{n}:{b} exact replay {v}',flush=True)
    print(f'{len(rows)} rows, {len(by_board)} parameter settings modulo B≤1 checked; {replayed} exact replays')
    with path.with_name('arm-lower.csv').open() as handle:
        arms=list(csv.DictReader(handle))
    for r in arms:
        n,b,p,c,z=map(int,(r[k] for k in ('N','B','opening','captured','pendant_remaining')))
        core,_,_,_,pendants=build(n,b)
        assert p in core and not any(q!=p and q%p==0 for q in core)
        assert c==sum(p%q==0 for q in core) and z==pendants
        mean,bound,lower=map(Fraction,(r[k] for k in ('residual_core_mean','child_temperature_bound','root_lower')))
        assert lower==(c+mean+Fraction(z,2))/2 and lower>=bound
        if solver:
            result=subprocess.check_output([solver,'arm',str(p)],input=descriptor(n,b),text=True)
            fields=result.strip().split(',')
            assert list(map(Fraction,fields[:6]))==[p,c,mean,z,bound,lower]
            if n==210 and b==0 and p==210:
                m,t=uncompressed_arm_components(solver,core,p)
                assert m==mean and t<=bound
    print(f'{len(arms)} separate one-sided root-arm witnesses checked')
    with path.with_name('rootless.csv').open() as handle:
        rootless=list(csv.DictReader(handle))
    for r in rootless:
        n,b,count=map(int,(r[k] for k in ('N','B','rootless_size')))
        parent=by_board[n,max(1,b)]
        assert count==parent[0]-1
        p,s,m,t=map(Fraction,(r[k] for k in ('P_start','S_start','rootless_mean','rootless_temperature')))
        assert m-t<=s<=m<=p<=m+t and 0<=s<=p<=count
        if solver and parent[1]<=max_core:
            output=subprocess.check_output([solver,'rootless'],input=descriptor(n,b),text=True)
            assert tuple(map(Fraction,output.strip().split(',')[:5]))==(count,p,s,m,t)
    print(f'{len(rootless)} rootless one-copy comparisons checked')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--solver')
    parser.add_argument('--max-core',type=int,default=512)
    parser.add_argument('--primecount',help='optional path to an independent primecount CLI')
    args=parser.parse_args()
    verify(Path(__file__).resolve().parent/'means.csv',args.solver,args.max_core,args.primecount)
