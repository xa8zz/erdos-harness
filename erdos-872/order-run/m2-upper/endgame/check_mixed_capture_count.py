from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement
from math import comb


def ordered_price(x, b):
    return sum(v*(F(b, b+1) if j < b else 1-F(1, (b+1)*2**(j-b+1)))
               for j, v in enumerate(x))


@cache
def value(x, b, pturn):
    if not x:
        return 0
    if pturn:
        vals = []
        for r in range(1, len(x)+1):
            for mask in range(1 << len(x)):
                if mask.bit_count() == r:
                    z = (v-((mask >> j) & 1) for j, v in enumerate(x))
                    vals.append(r+value(tuple(sorted(filter(None, z), reverse=True)), b, False))
        for i, v in enumerate(x):
            for k in range(1, min(b, v)+1):
                z = (*x[:i], v-k, *x[i+1:])
                vals.append(k+value(tuple(sorted(filter(None, z), reverse=True)), b, False))
        return max(vals)
    return min(value(tuple(sorted(filter(None, (*x[:i], v-1, *x[i+1:])),
                                  reverse=True)), b, True) for i, v in enumerate(x))


def finite_checks():
    cases = 0
    worst = F(0)
    for r in range(1, 6):
        for b in range(1, 5):
            for xx in combinations_with_replacement(range(1, 9), r):
                x = tuple(reversed(xx))
                v = ordered_price(x, b)
                s, p = value(x, b, False), value(x, b, True)
                assert v-b*b-1 <= s <= v
                assert v-b*b-1 <= p <= v+max(b, r)
                worst = max(worst, v-s)
                if len(set(x)) == 1 and r >= b:
                    assert v == (r-1+F(1, (b+1)*2**(r-b)))*x[0]
                cases += 1
    return cases, worst


if __name__ == "__main__":
    print("both-starter comparisons and max S opening gap:", *finite_checks())
    m, b = comb(48, 12), 2**36
    assert F(m-b-1, b+1) > F(138106, 10_000_000)
    print("rank-49 trade m, pure cap, excess lower per minimum stock:", m, b, F(m-b-1, b+1))
