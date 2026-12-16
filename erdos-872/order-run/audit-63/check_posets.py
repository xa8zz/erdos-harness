"""Exhaust the two color orders on small posets and verify prime swaps and dyadic charges."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import isqrt, log


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


class Board:
    def __init__(self, xs, relation):
        self.xs = tuple(xs)
        self.all = (1 << len(self.xs)) - 1
        self.lo = tuple(
            sum(1 << j for j, y in enumerate(self.xs) if relation(y, x))
            for x in self.xs
        )
        self.hi = tuple(
            sum(1 << j for j, y in enumerate(self.xs) if relation(x, y))
            for x in self.xs
        )
        self.closed = tuple(a | b for a, b in zip(self.lo, self.hi))

    def states(self):
        for ds in range(self.all + 1):
            if any(self.lo[j] & ~ds for j in bits(ds)):
                continue
            other = self.all ^ ds
            us = other
            while True:
                if not any(self.hi[j] & ~us for j in bits(us)):
                    yield ds, us
                if not us:
                    break
                us = (us - 1) & other

    def solver(self, weights=None, endpoints=False):
        @cache
        def wt(m):
            return sum(weights[j] for j in bits(m))

        @cache
        def rec(m, p):
            if not m:
                return 0
            opts = []
            for j in bits(m):
                bit = 1 << j
                if endpoints:
                    check = self.hi if p else self.lo
                    if m & check[j] != bit:
                        continue
                pay = 1 if weights is None else wt(m & self.lo[j] & (~0 if p else ~bit))
                opts.append(pay + rec(m & ~self.closed[j], not p))
            return (max if p else min)(opts)

        return rec, wt


def arithmetic(xs):
    return Board(xs, lambda x, y: y % x == 0)


def finite_states():
    posets = comparisons = agreements = 0
    for n in range(1, 6):
        possible = list(combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            es = {possible[j] for j in bits(mask)}
            if any(
                (a, b) in es and (b, c) in es and (a, c) not in es
                for a, b, c in combinations(range(n), 3)
            ):
                continue
            posets += 1
            b = Board(range(n), lambda x, y, es=es: x == y or (x, y) in es)
            w = tuple((i * i + 3 * mask + i * mask) % 7 for i in range(n))
            end, _ = b.solver(w, endpoints=True)
            rec, wt = b.solver(w)
            st = {}
            for d, u in b.states():
                m = b.all & ~(d | u)
                st[d, u] = {p: wt(d) + rec(m, p) for p in (False, True)}
                assert all(rec(m, p) == end(m, p) for p in (False, True))
                assert st[d, u][True] >= st[d, u][False]
                agreements += 2
            for (d, u), a in st.items():
                for (e, v), c in st.items():
                    if d & ~e == 0 and v & ~u == 0:
                        assert all(a[p] <= c[p] for p in (False, True))
                        comparisons += 2
            end.cache_clear()
            rec.cache_clear()
    print(
        f"posets={posets} endpoint-state/turn agreements={agreements} ordered-state/turn pairs={comparisons}"
    )


def finite_arithmetic():
    shadow = opens = 0
    raw_open2_fail = raw_order_fail = raw_endpoints_fail = None
    for n in range(2, 28):
        b = arithmetic(range(2, n + 1))
        o = arithmetic([x for x in b.xs if x & 1])
        raw, _ = b.solver()
        raw_p, raw_s = raw(b.all, True), raw(b.all, False)
        if raw_p < raw_s and raw_order_fail is None:
            raw_order_fail = n, raw_p, raw_s
        raw_open2 = 1 + raw(b.all & ~b.closed[0], True)
        if raw_s < raw_open2 and raw_open2_fail is None:
            raw_open2_fail = n, raw_p, raw_s, raw_open2
        raw_ends, _ = b.solver(endpoints=True)
        if (raw_ends(b.all, True), raw_ends(b.all, False)) != (
            raw_p,
            raw_s,
        ) and raw_endpoints_fail is None:
            raw_endpoints_fail = (
                n,
                (raw_p, raw_s),
                (raw_ends(b.all, True), raw_ends(b.all, False)),
            )
        end, _ = b.solver((1,) * len(b.xs), endpoints=True)
        prime_values = [
            end(b.all & ~b.hi[j], True) for j, l in enumerate(b.lo) if l == 1 << j
        ]
        assert end(b.all, False) == min(prime_values) == prime_values[0]
        assert prime_values == sorted(prime_values)
        opens += len(prime_values)
        patterns = (
            list(product((0, 1), repeat=len(o.xs)))
            if n <= 14
            else [(1,) * len(o.xs), tuple((x * x + x * n) % 5 for x in o.xs)]
        )
        for w in patterns:
            odd_lookup = dict(zip(o.xs, w))
            bfunc, _ = b.solver(
                tuple(odd_lookup.get(x, 0) for x in b.xs), endpoints=True
            )
            ofunc, _ = o.solver(w, endpoints=True)
            for p in (False, True):
                assert bfunc(b.all, p) == ofunc(o.all, p)
                shadow += 1
            bfunc.cache_clear()
            ofunc.cache_clear()
        raw.cache_clear()
        raw_ends.cache_clear()
        end.cache_clear()
    print(f"intervals=26 prime options={opens} odd-shadow comparisons={shadow}")
    print(f"first literal endpoint restriction disagreement: {raw_endpoints_fail}")
    print(
        f"raw order reversal on full tested intervals: {raw_order_fail}; raw 2 suboptimal on tested intervals: {raw_open2_fail}"
    )


def examples():
    b = arithmetic((2, 3, 5, 6, 10, 15))
    raw, _ = b.solver()
    assert (raw(b.all, True), raw(b.all, False)) == (2, 3)
    assert {
        b.xs[j]: (raw(b.all & ~b.closed[j], True), raw(b.all & ~b.closed[j], False))
        for j in range(len(b.xs))
    } == dict.fromkeys(b.xs, (2, 1))
    b = arithmetic((2, 3))
    end, _ = b.solver((0, 1), endpoints=True)
    assert (end(b.all, False), end(b.all & ~b.hi[0], True)) == (0, 1)
    print(
        "literal arithmetic subboard C6 has starts (2,3); nonunit weights on {2,3} make S=2 suboptimal"
    )


def arithmetic_lemmas():
    pair_count = 0
    for n in (12, 23, 49, 80, 120, 220):
        primes = [
            x
            for x in range(2, n + 1)
            if not any(x % d == 0 for d in range(2, isqrt(x) + 1))
        ]
        for p, q in combinations(primes, 2):
            vals = [x for x in range(2, n + 1) if x % p]
            fwd = {}
            for x in vals:
                a, k = x, 0
                while a % q == 0:
                    a //= q
                    k += 1
                fwd[x] = a * p**k
            inv = {v: k for k, v in fwd.items()}
            assert len(inv) == len(fwd)
            for a, b in fwd.items():
                assert b <= a and b % q
                for d in range(2, b + 1):
                    if b % d == 0:
                        assert d in inv and a % inv[d] == 0
            pair_count += 1
    tower_count = 0
    for n in (50, 100, 1000, 10000, 100003, 261881):
        B = int(n / log(n) ** 3)
        if not B:
            continue
        cutoff = 1 + 3 * log(log(n)) / log(2)
        exceptional = sum(1 for x in range(1, n + 1) if x // (x & -x) <= B)
        assert exceptional <= B * (1 + (log(n / B) + 1) / log(2))
        for u in range((B + 1) | 1, n + 1, 2):
            assert (n // u).bit_length() <= cutoff
            tower_count += 1
    moment_count = 0
    for n in (20, 40, 65, 140):
        for k in (2, 3, 4, 5, 8, 13):
            for r in range(1, 5):
                s = sum(
                    sum(x % d == 0 for d in range(1, k + 1)) ** r
                    for x in range(1, n + 1)
                )
                from math import lcm

                comp = sum(
                    Fraction(1, lcm(*ds)) for ds in product(range(1, k + 1), repeat=r)
                )
                assert Fraction(s, n) <= comp
                moment_count += 1
    print(
        f"prime-pair divisor-closure checks={pair_count} large odd towers={tower_count} finite rational moment checks={moment_count}"
    )


if __name__ == "__main__":
    finite_states()
    finite_arithmetic()
    examples()
    arithmetic_lemmas()
