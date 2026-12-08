from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

T = F(49,100)
Q = 10**9
PAY = 10**12


def ceil(x):
    return -(-x.numerator//x.denominator)


def dyadic_strict(r):
    k = ceil(r)
    return F(1, 1 << (k.bit_length()-1))


def actual(current_new, history):
    normal = F(1)
    sizes = []
    for v in history:
        normal *= v
        sizes.append((1-v)/normal)
    charge = Counter()
    for hi, v in enumerate(sizes):
        for n in range(hi+1):
            for omits in combinations(sizes[:hi],n):
                charge[hi+1] += dyadic_strict((1+v+sum(omits))/(1-current_new))
    return sum(charge.values()), charge


def scalar(history):
    s = F(0)
    for v in reversed(history):
        s = v/(1-v)+v/(1-T*v)+2*v*s
    return s


def check(u,v):
    actual_total, groups = actual(u,v)
    old = v[3:]
    far = 8*prod_f(v[:3])*scalar(old)*(1-u) if old else F(0)
    near = sum(groups[l] for l in (1,2,3))
    assert actual_total<=near+far
    top = [F(ceil(x*Q),Q) for x in v[:3]]
    lower = F((u*Q).__floor__(),Q)
    exact_upward_near = actual(lower, top)[0]
    amounts = [int(F(1-t)*Q/prod_f(top[:i+1])) for i,t in enumerate(top)]
    rounded_near = F(0)
    for r in range(1,len(amounts)+1):
        for omitted in combinations(amounts,r):
            k = (Q+sum(omitted)-1)//(Q-int(lower*Q))+1
            rounded_near += F(ceil(PAY*F(1,1<<(k.bit_length()-1))),PAY)
    int_far = F(ceil(8*prod_f(top)*scalar(old)*Q),Q)*(1-lower) if old else F(0)
    assert rounded_near>=exact_upward_near>=near
    assert rounded_near+int_far>=actual_total
    return int(any(a>b for a,b in [(rounded_near,near),(int_far,sum(groups[l] for l in groups if l>=4))]))


def prod_f(xs):
    total=F(1)
    for x in xs:
        total*=x
    return total


if __name__ == '__main__':
    for k in range(1,40):
        for value, expected in [(F(2**k-1), F(1,2**(k-1))),
                                (F(2**k-1)+F(1,Q),F(1,2**k)),
                                (F(2**k),F(1,2**k)),
                                (F(2**k)+F(1,Q),F(1,2**k))]:
            assert dyadic_strict(value)==expected
    rng=Random(301380)
    digits=[F(1,Q),F(1,1000),F(1,15),F(1,7),F(1,5),F(1,3),F(2,5),F(3,7),T]
    cases=0
    for j in range(4):
        for history in product(digits,repeat=j):
            for u in [F(0),F(1,Q),F(1,7),T]:
                check(u,history)
                cases+=1
    for _ in range(300):
        v=[rng.choice(digits) for _ in range(rng.randrange(4,12))]
        u=rng.choice(digits)
        check(u,v)
        cases+=1
    print(f'{cases} finite exact-rational histories/transitions including empty history; 156 strict dyadic boundary tests')
