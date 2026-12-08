"""Independent exact finite checks of nesting, floor, occupancy, and presweep assumptions."""

from fractions import Fraction
from functools import cache
from math import isqrt, prod


@cache
def primes(x):
    return tuple(p for p in range(2, x+1) if x % p == 0 and
                 all(p % d for d in range(2, isqrt(p)+1)))


@cache
def roots(n):
    live = []
    for r in range(2, n+1):
        if r*min(primes(r)) > n and not any(r % z == 0 for z in live):
            live.append(r)
    return tuple(live)


@cache
def paths(n, depth):
    return tuple((r, *suffix) for r in roots(n)
                 for suffix in (paths(n//r, depth-1) if depth > 1 else ((),)))


def main():
    npaths = ncones = 0
    for n in range(2, 501):
        for d in range(1, 5):
            covered = set()
            for path in paths(n, d):
                leaf = prod(path)
                q = n
                used = set()
                for r in path:
                    assert all(p > q//r for p in primes(r))
                    assert not (used & set(primes(r)))
                    used.update(primes(r))
                    q //= r
                assert q == n//leaf and q**(2**d) <= n
                members = set(range(leaf, n+1, leaf))
                assert not (members & covered)
                covered.update(members)
                outer = path[0]
                for p in used - ({outer} if primes(outer) == (outer,) else set()):
                    assert p*p <= n
                assert all(p > Fraction(n, leaf) for p in used)
                npaths += 1
                ncones += len(members)
    print(npaths, "terminal paths;", ncones, "cone occupancies; depth<=4, N<=500")


if __name__ == "__main__":
    main()
