"""Exact small profile checks for the rank-conditioned transfer and S-first bridge."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod

from coupon_certificate import Box
from game_audit import Board, bits


def partitions(total, cap, left=()):
    if not total:
        yield left
    for x in range(min(cap, total), 0, -1):
        yield from partitions(total-x, x-1, (*left, x))


def lam(t):
    s = 1 // t
    return F(s, s+1)


def profiles(den):
    n = 0
    for raw in partitions(den, den-1):
        seq = [F(v,den) for v in raw]
        u = F(1)
        for rank, x in enumerate(seq, 1):
            u -= x
            if x > u:
                break
        if rank > 2 or not u:
            continue
        tail = seq[rank:]
        visible = seq if rank == 2 else tail
        actual = prod(lam(v) for v in visible)
        for x,y in combinations(visible,2):
            if x+y < F(1,2):
                actual /= 1+4*x*y
        top = prod(lam(v) for v in seq[:rank]) if rank == 2 else 1
        if tail[0] <= u/2:
            assert sum(4*x*y for x,y in combinations(tail,2)) >= u*u
            h = Box(F(1,1)/(1+u)) * Box(-F(89,100)*u*u).exp()
            if rank == 2:
                h /= 1+4*seq[1]*u
        else:
            v = 1-tail[0]/u
            h = Box(min(F(1)/(1+u),lam(tail[0])/((1+u*v)*(1+4*u*u*v*(1-v)))))
            if rank == 2:
                for x in seq[:rank]:
                    if x+u*v < F(1,2):
                        h /= 1+4*x*u*v
                    if x+u*(1-v) < F(1,2):
                        h /= 1+4*x*u*(1-v)
        assert actual <= top*h.b, (raw,actual,h.b)
        n += 1
    return n


def start_orders():
    for n in range(2,21):
        board = Board(n)
        live = board.full & ~1
        @cache
        def solve(mask, pro):
            if not mask:
                return 0
            return (max if pro else min)(1+solve(mask & ~board.comp[i],not pro) for i in bits(mask))
        forced = 1+solve(live & ~board.comp[1],True)
        assert solve(live,False) <= forced <= board.opt(board.full,2)
        board.opt.cache_clear()
    print("forced-two Shortener-first bridge verified for N=2,...,20")


if __name__ == "__main__":
    print("child-conditioned distinct-factor profiles:", sum(profiles(n) for n in range(6,37)))
    start_orders()
