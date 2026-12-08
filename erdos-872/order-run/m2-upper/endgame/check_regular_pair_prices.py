from fractions import Fraction as F
from functools import cache
from itertools import combinations
from random import Random


@cache
def cap(D, a, b):
    return max(j * ((D - j*a) // b) for j in range(1, (D-b)//a+1))


def exact_frontiers():
    cases = transitions = 0
    for D in range(3, 59):
        for t in range(2, D+1):
            b0 = D//t
            best = [F(s//t, b0) for s in range(D+1)]
            for a in range(1, (t+1)//2):
                b = t-a
                B = cap(D, a, b)
                rectangles = [(l*a+r*b, F(l*r, B)) for l in range(1, (D-b)//a+1)
                              for r in range(1, (D-l*a)//b+1)]
                best = [max([v]+[best[x-s]+q for s, q in rectangles if s <= x])
                        for x, v in enumerate(best)]
                transitions += len(rectangles)
            assert max(best) <= 1
            cases += 1
    return cases, transitions


def collar_samples():
    rng = Random(872)
    D, h, K = 200000, 1, 17
    tested = tags = joint = 0
    for _ in range(6000):
        t = rng.randrange(34000, 71000)
        values = []
        for g in range(rng.randrange(1, 4)):
            a = rng.randrange(12900, int(t*.46))
            b = t-a
            values += [a+rng.randrange(-1, 2) for j in range(rng.randrange(1, 4))]
            values += [b+rng.randrange(-1, 2) for j in range(rng.randrange(1, 4))]
        values += [t+rng.randrange(-1, 2) for _ in range(rng.randrange(3))]
        rng.shuffle(values)
        donor = []
        for v in values:
            if sum(donor)+v <= D:
                donor.append(v)
        total = F(0)
        taken = 0
        singleton = pairs = False
        for a in donor:
            if abs(a-t) <= h and all(abs(j*a-D) > 2*K*K*h for j in range(1, K+1)):
                total += F(1, D//a)
                taken += 1
                singleton = True
        for a, b in combinations(donor, 2):
            if abs(a+b-t) > h or abs(a-b) <= 2*K*K*h:
                continue
            if any(abs(j*a+k*b-D) <= 2*K*K*h for j in range(1, K+1)
                   for k in range(1, K+1-j)):
                continue
            total += F(1, cap(D, a, b))
            taken += 1
            pairs = True
        assert total <= 1, (t, donor, total)
        tested += int(taken > 0)
        joint += int(singleton and pairs)
        tags += taken
    return tested, tags, joint


if __name__ == "__main__":
    print("exact frontiers and rectangle alternatives:", *exact_frontiers())
    print("nonempty perturbed donors, captured tags, mixed-rank donors:", *collar_samples())
