from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import factorial, lcm


def constants():
    assert sum(F(7, 10)**k/factorial(k) for k in range(4)) > 2
    q = F(3, 4)
    assert q/(1-q) == 3 and 4*q/(1-q)**2 == 48
    assert 2*(1+3) + 48*F(1, 2) == 32
    a, b = F(5, 2), F(14, 5)
    assert F(1, 2) + a*a/(4*b) == F(237, 224)
    t = F(7, 2)
    assert F(1, 2) + a/t - b/t**2 == F(69, 70)
    assert a*t > 2*b
    assert F(237, 224)**10*F(7, 9)**3 < F(99, 100)**10
    assert F(10, 3) + F(40, 3)/(1-F(99, 100)) == F(4010, 3)
    assert F(4010, 3) < F(5, 2)**8
    assert 24 < F(5, 2)**4
    assert 268/F(9, 100) < 3000
    upper = F(96253648513402881, 159968636582790500)
    floor = F(48007, 80000)
    width = upper - floor
    assert width == F(41355089284413893, 25594981853246480000)
    assert 618*width < 1 < 619*width
    return width


H = ((F(8, 15),), (F(7, 15), F(5, 15)), (F(6, 15), F(4, 15), F(3, 15)))


@cache
def coupon(cost, budget):
    sufficient = sum(cost)
    assert 0 < sufficient <= budget
    if len(cost) == 1:
        return budget//cost[0]
    c = cost[0]
    return max(k*coupon(cost[1:], budget-k*c) for k in range(1, 2+(budget-sufficient)//c))


@cache
def weight(word):
    if not word:
        return F(1)
    names, residual = [], F(1)
    for h in word:
        head = H[h]
        names.extend(residual*x for x in head)
        residual *= 1-sum(head)
    ncur = len(H[word[0]])
    den = lcm(*(x.denominator for x in names))
    units = [int(x*den) for x in names]
    factor = F(1, 2)
    for k in range(1, len(units) + 1):
        for ix in combinations(range(len(units)), k):
            if all(i in ix for i in range(ncur)):
                continue
            best = coupon(tuple(sorted((units[i] for i in ix), reverse=True)), den)
            factor *= F(best, best + 1)
    return factor * weight(word[1:])


def cut_checks():
    wordwise = partitions = 0
    for r in (1, 2, 3):
        for i, j in ((1, 1), (2, 1), (1, 2)):
            l = list(product(range(r), repeat=i))
            s = list(product(range(r), repeat=j))
            lower = F(0)
            for a in l:
                for b in s:
                    w = weight(a+b)
                    uncrossed = weight(a)*weight(b)
                    assert w <= uncrossed
                    assert w*(1 << (32*(8**r))) >= uncrossed
                    lower += w
                    wordwise += 1
            z = sum(map(weight, l))*sum(map(weight, s))
            assert lower <= z
            assert lower*(1 << (32*(8**r))) >= z
            partitions += 1
    return wordwise, partitions


def clipped_period():
    checks = 0
    for period, unsafe, drop in product((17, 23, 47), (3, 6), (1, 2, 4)):
        assert unsafe + drop < period
        def marked(t):
            return t % period in set(range(unsafe)) | set(range(period-drop, period))
        count = [0]
        for t in range(5*period):
            count.append(count[-1]+marked(t))
        for y in range(drop, len(count)):
            for yp in range(y+1-drop):
                d = count[y] - count[yp]
                if y % period < unsafe:
                    assert d >= drop
                assert d >= 0
                assert count[y] <= (y//period+1)*(unsafe+drop)
                checks += 1
    return checks


if __name__ == "__main__":
    print("audited maximal gain exponent:", constants())
    print("exact capped word and partition cut comparisons:", *cut_checks())
    print("absolute-band parent/child checks:", clipped_period())
