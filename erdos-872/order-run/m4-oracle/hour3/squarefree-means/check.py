#!/usr/bin/env python3
"""Independent exact Fraction DP over explicit labelled squarefree products."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import isqrt, prod
import argparse
import random
import subprocess
from run import evaluate,descriptor
from primecount import PrimeCount, build_large
from root import build


def full_board(n, b):
    primes = [p for p in range(max(2,b+1), n+1) if all(p%d for d in range(2,isqrt(p)+1))]
    out = [1]
    for k in range(1,len(primes)+1):
        if prod(primes[:k]) > n:
            break
        out.extend(prod(ps) for ps in combinations(primes,k) if prod(ps)<=n)
    return sorted(out)


def at(c,t):
    for x,h,s in reversed(c):
        if x<=t:
            return h+s*t
    raise AssertionError(t)


def raw_join(L,R):
    points={Q(0)}
    for c in L+R:
        points.update(s[0] for s in c)
    ordered=sorted(points)
    for i,a in enumerate(ordered):
        b=ordered[i+1] if i+1<len(ordered) else None
        for curves in (L,R):
            for l,r in combinations(curves,2):
                da=at(l,a)-at(r,a)
                db=at(l,a+1)-at(r,a+1) if b is None or a+1<b else at(l,b)-at(r,b)
                h=Q(1) if b is None or a+1<b else b-a
                slope=(db-da)/h
                if slope:
                    x=a-da/slope
                    if a<x and (b is None or x<b):
                        points.add(x)
    ordered=sorted(points)
    lc,rc=[],[]
    for i,a in enumerate(ordered):
        b=ordered[i+1] if i+1<len(ordered) else a+100000
        left=lambda x:max(at(c,x) for c in L)
        right=lambda x:min(at(c,x) for c in R)
        la,ra=left(a),right(a)
        ls=(left(b)-la)/(b-a)
        rs=(right(b)-ra)/(b-a)
        assert ls in (-1,0) and rs in (0,1)
        if la==ra:
            meet=a
        elif ls<rs and la-ra<=(rs-ls)*(b-a):
            meet=a+(la-ra)/(rs-ls)
        else:
            meet=None
        if meet is None or meet>a:
            lc.append((a,la-ls*a,ls))
            rc.append((a,ra-rs*a,rs))
        if meet is not None:
            value=la+ls*(meet-a)
            lc.append((meet,value,0))
            rc.append((meet,value,0))
            return tuple(lc),tuple(rc),meet,value
    raise AssertionError('no freeze')


def raw_oracle(vertices):
    n=len(vertices)
    down=[sum(1<<j for j,p in enumerate(vertices) if q%p==0) for q in vertices]
    up=[sum(1<<j for j,p in enumerate(vertices) if p%q==0) for q in vertices]
    zero=((Q(0),Q(0),0),)

    @cache
    def get(m):
        if not m:
            return zero,zero,Q(0),Q(0)
        L,R=[],[]
        for i in range(n):
            if not (m>>i)&1:
                continue
            if up[i]&m==1<<i:
                d=down[i]&m
                _,r,_,_=get(m^d)
                L.append(tuple((x,h+d.bit_count(),s-1) for x,h,s in r))
            if down[i]&m==1<<i:
                l,_,_,_=get(m^ (up[i]&m))
                R.append(tuple((x,h,s+1) for x,h,s in l))
        return raw_join(L,R)
    return get


def check(exe, limit):
    checks=0
    rng=random.Random(872)
    for n in range(1,limit+1):
        for b in (0,2,3,5,7,11):
            values=full_board(n,b)
            if len(values)>12:
                continue
            expected=raw_oracle(values)((1<<len(values))-1)
            row=evaluate(exe,n,b)
            assert int(row['size'])==len(values)
            assert Q(row['temperature'])==expected[2] and Q(row['mean'])==expected[3], (n,b,values,row,expected)
            if rng.randrange(3)==0:
                raw=evaluate(exe,n,b,compress=False,low_swaps=False)
                assert Q(raw['mean'])==expected[3]
                rootless=raw_oracle(values[1:])((1<<(len(values)-1))-1)
                result=subprocess.check_output([exe,'rootless'],text=True,input=descriptor(n,b))
                count,p,s,m,t,_=result.strip().split(',')
                assert int(count)==len(values)-1
                assert tuple(map(Q,(p,s,m,t)))==(rootless[0][0][1],rootless[1][0][1],rootless[3],rootless[2])
            checks+=1
    # This fixture has no triples, but has the fully interacting five-label 1-skeleton.
    row=evaluate(exe,12317,100)
    assert int(row['core_size'])==16 and Q(row['mean'])==Q(1459,4)
    print(f'{checks} raw labelled exact Fraction DPs plus published 12317 fixture passed')
    pc=PrimeCount(10**8)
    for n,p in [(10,4),(100,25),(1000,168),(10000,1229),(100000,9592),
                (1000000,78498),(10000000,664579),(100000000,5761455)]:
        assert pc.pi(n)==p
    for _ in range(30):
        n=rng.randrange(1000,500000)
        b=rng.randrange(isqrt(n)//2,isqrt(n)+50)
        a,al,ah,_,z=build(n,b)
        c,cl,ch,_,zz=build_large(n,b)
        assert (a,al,ah,z)==(c,cl,ch,zz)
    print('Known prime counts through 10^8 and 30 explicit-sieve comparisons passed')
    for _ in range(40):
        n=rng.randrange(20,3000); b=rng.randrange(0,40)
        primes=[p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
        allowed=bytearray(b'\1')*(n+1);allowed[0]=0
        for p in primes:
            q=p if p<=b else p*p
            if q<=n:
                allowed[q:n+1:q]=b'\0'*((n-q)//q+1)
        expected={p for p in range(1,n+1) if allowed[p]}
        core,low,high,_,z=build(n,b)
        outside=expected-set(core)
        assert set(core)<=expected and len(outside)==z
        assert all(p in primes and all(x==p or x%p for x in expected) for p in outside)
    print('40 independent squarefree/rough sieve checks passed')
    positions=0
    for n,b in [(30,0),(70,0),(105,2),(150,3),(250,5),(12317,100)]:
        desc=descriptor(n,b)
        labels=list(map(int,desc.splitlines()[1].split()))
        rows=[]; expected=[]
        for _ in range(30):
            idx=rng.sample(range(len(labels)),rng.randrange(0,min(10,len(labels))+1))
            vals=[labels[i] for i in idx]
            game=raw_oracle(vals)
            expected.append(game((1<<len(vals))-1)[2:])
            rows.append(' '.join(map(str,[len(idx),*idx])))
        result=subprocess.check_output([exe,'positions'],text=True,input=desc+'\n'.join(rows)+'\n')
        observed=[tuple(map(Q,line.split(','))) for line in result.splitlines()]
        assert len(observed)==len(expected)
        for (m,t,bound),(et,em) in zip(observed,expected):
            assert (m,t)==(em,et) and bound>=t
        positions+=len(rows)
    print(f'{positions} induced-position exact summaries, temperatures and full curves matched raw Fraction DP')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('solver')
    parser.add_argument('--limit',type=int,default=30)
    args=parser.parse_args()
    check(args.solver,args.limit)
