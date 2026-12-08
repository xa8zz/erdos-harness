from fractions import Fraction
from functools import cache
from math import comb, prod
from random import Random


@cache
def boxes(cost, budget, floors):
    if not cost:
        return 1
    x, tail = cost[0], cost[1:]
    k, other = floors[0], floors[1:]
    return max((i * boxes(tail, budget - i*x, other)
                for i in range(k, 1+(budget-sum(j*a for j,a in zip(tail,other)))//x)),
               default=0)


def balanced_product(total, dimensions):
    q, r = divmod(total, dimensions)
    return (q+1)**r * q**(dimensions-r)


candidates = [
    (balanced_product(h, 165) * balanced_product((1500-3*h)//2, 135), h)
    for h in range(165, 411)
]
best, heavy = max(candidates)
assert (best, heavy) == (1 << 290, 320)
assert comb(300,165) > 10*best
assert Fraction(3,2)**3 < 4
assert Fraction(2,3)*(750-300-Fraction(165,2))+Fraction(135,3) == 290
print("exact Hamming-slice inequality:", comb(300,165), ">", 8*(1<<290))
print("exact dedicated cap:", best, "= 2^290; 320 heavy copies, 270 light")

rng = Random(87206)
tested = 0
for _ in range(2000):
    n = rng.randint(1, 5)
    costs = tuple(rng.randint(1, 9) for _ in range(n))
    floors = tuple(rng.randint(1, 4) for _ in range(n))
    t = sum(costs)
    C = sum(x*k for x,k in zip(costs,floors))+rng.randrange(11)
    j = rng.randint(0,5)
    k = C//t
    b0 = boxes(costs,C,floors)
    b1 = boxes(costs,C+j*t,floors)
    assert k*b1 >= (k+j)*b0
    tested+=1
print("exact dynamic integer box extension checks:", tested)
