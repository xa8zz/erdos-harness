from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from random import Random


def mul(a,b,q,mod):
    out=0
    while b:
        if b&1:out^=a
        a<<=1
        if a&q:a^=mod
        b>>=1
    return out


def channels(q,mod):
    for a in range(1,q):assert {mul(a,b,q,mod) for b in range(q)}==set(range(q))
    rng=Random(q);owner={};pack={}
    test=0
    for a in range(q+1):
        k=2+(a%3)
        for b in range(q):
            line=[(x*q+(mul(a,x,q,mod)^b)) if a<q else b*q+x for x in range(q)]
            rng.shuffle(line)
            group=[tuple(line[i:i+k]) for i in range(0,q-k+1,k)]
            for e in combinations(sorted(line),2):
                assert e not in owner;owner[e]=(a,b,k)
            for i,H in enumerate(group):
                for e in combinations(sorted(H),2):
                    assert e not in pack;pack[e]=(a,b,k,i)
            for oldw in [1,2,4,8,16]:
                for neww in [1,2,4]:
                    if neww>oldw:continue
                    for j in range(0,len(group),neww):
                        hs=group[j:j+neww]; old=group[j//oldw*oldw:(j//oldw+1)*oldw]
                        assert all(x in old for x in hs)
                        if len(hs)>1:
                            e=tuple(sorted((hs[0][0],hs[-1][-1])))
                            assert owner[e]==(a,b,k) and e not in pack
                        test+=1
    assert len(owner)==comb(q*q,2)
    return len(owner),len(pack),test


def priority():
    rng=Random(625872);checks=0
    for _ in range(170):
        n=9;k=rng.choice([2,3])
        packets=list(combinations(range(n),k));rng.shuffle(packets);packets=packets[:22]
        mask=(1<<len(packets))-1
        frozen=[rng.getrandbits(len(packets)) for _ in range(3)]
        tests=set()
        for V in range(1<<n):
            seen=sum(1<<h for h,p in enumerate(packets) if all(V>>x&1 for x in p))
            tests.add(seen)
            for old in frozen:tests.add(seen&old)
            tests.add(seen&frozen[0]&frozen[2])
        tests=list(tests);prices=[1]*len(tests); start=len(tests)
        D=U=0; step=0
        while mask:
            cand=[i for i in range(len(packets)) if mask>>i&1]
            incidence=lambda i:sum(w for t,w in zip(tests,prices) if t>>i&1)
            p=max(cand,key=incidence);D|=1<<p;mask^=1<<p
            prices=[w*(3 if v>>p&1 else 4) for v,w in zip(tests,prices)]
            cand=[i for i in range(len(packets)) if mask>>i&1]
            if cand:
                s=max(cand,key=incidence) if rng.randrange(3) else rng.choice(cand)
                U|=1<<s;mask^=1<<s
                prices=[w*(5 if v>>s&1 else 4) for v,w in zip(tests,prices)]
            else:
                prices=[4*w for w in prices]
            step+=1;assert sum(prices)<=start*16**step
        for V,v in zip(tests,prices):
            a=(V&D).bit_count();b=(V&U).bit_count()
            assert F(v,16**step)==F(3,4)**a * F(5,4)**b
            checks+=1
    return checks


def role():
    rng=Random(650625);n=0
    for _ in range(115):
        v=[rng.randint(2,15)]
        for i in range(7):
            z=sum(v)
            v.insert(0,rng.randint(z*101//99+1,4*z+1))
        for p in range(1,len(v)):
            xs=v[:p]
            for m in range(1<<p):
                row=[i for i in range(p) if m>>i&1]
                miss=next((i for i in range(p) if i not in row),p)
                Y=sum(v[miss:]);z=v[p];f=sum(xs[i] for i in row if i>=miss)
                if miss<p:assert (Y-f)*200>=101*Y
                for j in row:
                    smaller=row.copy();smaller.remove(j)
                    mm=next((i for i in range(p) if i not in smaller),p)
                    assert sum(v[mm:])>=Y
                    n+=1
    return n


if __name__=="__main__":
    for q,poly in ((8,0b1011),(16,0b10011),(32,0b100101)):
        print("GF",q,"actual pairs, packet pairs, nested group tests:",channels(q,poly))
    print(priority(),"all-V / frozen-row exponential-price checks")
    print(role(),"proper-row capacity classifications at superincreasing integral logs")
