from itertools import combinations
from math import prod
from random import Random

N=1549571792456577201
A=409614536731847


def prime(n):
    if n<2:return False
    if n%2==0:return n==2
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    assert n<2**64
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        v=pow(a,d,n)
        if v in (1,n-1):continue
        for _ in range(s-1):
            v=v*v%n
            if v==n-1:break
        else:return False
    return True


def positions(rows):
    down=set();up=set()
    def state(fs):
        n=prod(fs)
        return "D" if n in down else "U" if any(n%u==0 for u in up) else "-"
    for j,(val,base) in enumerate(rows):
        q,r=divmod(val,prod(base));assert r==0
        fs=base if q==1 else (*base,q)
        assert len(set(fs))==len(fs) and all(map(prime,fs)) and state(fs)=="-"
        ds={prod(x) for i in range(1,len(fs)+1) for x in combinations(fs,i)}
        if j%2==0:
            assert N//2<val<=N
            down.update(ds)
        else:
            assert ds-{val}<=down
            up.add(val)
    return state


def check_actual():
    assert positions([(774785896228290947,(7,11,13)),(774785896228288751,()),
                      (778677234327241147,(A,)),(774785896228288753,()),
                      (857323225379755771,(A,7,13))])((A,7,13))=="D"
    s=positions([(774785896228288679,(7,)),(774785896228288787,()),
                 (774785896228288813,(11,)),(774785896228288793,()),
                 (774785896228288633,(13,)),(91,(7,13)),
                 (774785896228289803,(11,13)),(774785896228288829,()),
                 (778677234327241147,(A,)),(774785896228288921,()),
                 (995772938795120057,(A,11,13))])
    assert s((A,7,13))=="U" and s((A,11,13))=="D"
    def cap(f):
        k=0
        while f*13<=N:k+=1;f*=13
        return k
    old,new=cap(1),cap(A)
    assert (1<<(old.bit_length()-1),1<<((new+1).bit_length()-1))==(16,4)
    assert A>(3*97*13)**4


def frontiers():
    rng=Random(3013801);cases=0
    for _ in range(400):
        digits=[rng.randrange(2,50)]
        for j in range(rng.randrange(2,11)):
            res=sum(digits)
            digits.insert(0,res*51//49+1+rng.randrange(1,3*res))
        total=sum(digits);n=len(digits);sums=[]
        for m in range(1<<n):
            rem=total;longest=0;open_top=True;val=0
            for i,x in enumerate(digits):
                if m>>i&1:
                    val+=x
                    if open_top and 2*x>rem:
                        longest+=1;rem-=x
                    else:open_top=False
            initial=next((j for j in range(n) if not m>>j&1),n)
            assert longest==initial
            sums.append(val);cases+=1
        sums.sort()
        assert min(b-a for a,b in zip(sums,sums[1:]))*50>=min(digits)
    return cases


if __name__=="__main__":
    check_actual()
    print("actual maximal/minimal histories, N",N,"old/new group widths 16/4")
    print(frontiers(),"canonical projections; intrinsic longest-prefix routing and frontier separation")
