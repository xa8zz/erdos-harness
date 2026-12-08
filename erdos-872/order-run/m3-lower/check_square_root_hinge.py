"""Full-board exact minimax of the 2q-family score, not total game length."""

from functools import lru_cache
from math import isqrt


def check(n):
    ys = range(2, n+1)
    masks = [sum(1 << (y-2) for y in ys if y % x and x % y) for x in ys]
    targets = {2*q for q in ys
               if n < 4*q <= 2*n and all(q % d for d in range(2, isqrt(q)+1))}

    @lru_cache(None)
    def score(pos, shorter):
        if not pos:
            return 0
        vals, remaining = [], pos
        while remaining:
            bit = remaining & -remaining
            i = bit.bit_length()-1
            remaining ^= bit
            vals.append((i+2 in targets)+score(pos & masks[i], not shorter))
        return (min if shorter else max)(vals)

    full = (1 << (n-1))-1
    assert score(full, False) == (len(targets)+1)//2
    assert score(full & masks[2], True) == len(targets)//2
    return score.cache_info().currsize


if __name__ == "__main__":
    ns = (17, 20, 22, 26, 27, 28)
    print(f"{2*len(ns)} full-board exact scores verified in {sum(map(check, ns))} states")
