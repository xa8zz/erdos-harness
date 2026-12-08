"""Build and directly replay true integer histories with prescribed residuals."""

from functools import lru_cache
from math import isqrt, prod


def divisors(x):
    return {d for j in range(1, isqrt(x) + 1) if x % j == 0 for d in [j, x // j]}


def support(x):
    out = set()
    p = 2
    while p * p <= x:
        if x % p == 0:
            out.add(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        out.add(x)
    return out


def primes(n):
    flags = bytearray(b"\1") * (n + 1)
    flags[:2] = b"\0\0"
    for x in range(2, isqrt(n) + 1):
        if flags[x]:
            flags[x * x :: x] = b"\0" * ((n - x * x) // x + 1)
    return [x for x in range(2, n + 1) if flags[x]]


def next_prime(n):
    for q in range(max(n + 1, 2), 2 * max(n, 2) + 1):
        if all(q % p for p in range(2, isqrt(q) + 1)):
            return q
    raise AssertionError(n)


def facets(f):
    return {a for a in f if not any(a != b and b % a == 0 for b in f)}


def construction_integers(target, copies=1, common_cap=None):
    target = set(target)
    assert target and 1 not in target
    down = {a for b in target for a in divisors(b)}
    below = down - target
    assert all(divisors(a) <= below for a in below), "nonconvex target"
    alpha = {p for x in target for p in support(x)}
    tag = next_prime(1)
    while tag in alpha:
        tag = next_prime(tag)
    extended = down | {a * tag for a in below}
    alpha.add(tag)
    holes = {
        y
        for a in extended for p in alpha for y in [a * p]
        if y not in extended and all(y // q in extended for q in support(y))
    }
    cap = common_cap or max(extended)
    assert cap >= max(extended)
    rim = next_prime(2 * cap)
    core_moves = {rim * rim} | holes | {rim * a for a in facets(extended)}
    lo = max(rim * 2, (4 * rim * rim if common_cap else max(core_moves)) // cap + 1)
    while True:
        qs = [next_prime(lo)]
        for _ in range(1, copies):
            qs.append(next_prime(qs[-1]))
        if qs[-1] < 2 * qs[0]:
            break
        lo *= 2
    n = cap * max(qs)
    inner = {q * tag * a for q in qs for a in facets(below)}
    allowed = alpha | {rim} | set(qs)
    moves = sorted((set(primes(n)) - allowed) | core_moves | inner)
    expected = {q * a for q in qs for a in target}
    return n, moves, expected, qs


def construction(target, copies=1, common_cap=None):
    return construction_integers(map(prod, target), copies, common_cap)


def replay(n, moves):
    live = bytearray(b"\1") * (n + 1)
    live[:2] = b"\0\0"
    pp = set(primes(n))
    for x in moves:
        assert live[x], ("illegal move", x)
        live[x::x] = b"\0" * (n // x)
        if x in pp:
            continue
        for d in range(2, isqrt(x) + 1):
            if x % d == 0:
                live[d] = live[x // d] = 0
    return {x for x in range(2, n + 1) if live[x]}


def value(board):
    board = tuple(sorted(board))
    mask = [sum(1 << i for i, y in enumerate(board) if not (x % y and y % x)) for x in board]

    @lru_cache(None)
    def go(r):
        if r == 0:
            return 0, 0
        opts = [go(r & ~g) for i, g in enumerate(mask) if (r >> i) & 1]
        return 1 + max(b for _, b in opts), 1 + min(a for a, _ in opts)
    return go((1 << len(board)) - 1)


def star_targets(m, split):
    centers = [3, 5]
    private = primes(12 * m + 20)[3 : 2 * m + 3]
    assert len(private) == 2 * m
    return [{x} for x in centers] + [
        {centers[int(j >= (m if split else 2 * m - 1))], p} for j, p in enumerate(private)
    ]


def check():
    n = 105
    moves = sorted((set(primes(n)) - {2, 3, 5, 7}) | {4, 9, 25, 49, 30})
    assert replay(n, moves) == {7 * x for x in [2, 3, 5, 6, 10, 15]}
    assert value(replay(n, moves)) == (2, 3)
    print("true C6 residual:", n, len(moves), sorted(replay(n, moves)))
    for m in [1, 2, 3]:
        same = set()
        for split in [False, True]:
            target = star_targets(m, split)
            n, moves, want, qs = construction(target, common_cap=max(map(max, target)) ** 2)
            assert replay(n, moves) == want
            assert value(want) == ((m + 1, m + 1) if split else (2 * m, 2))
            same.add((n, tuple(qs), len(moves)))
            print(f"star m={m} split={split}: n={n}, q={qs}, plies={len(moves)}, live={len(want)}")
        assert len(same) == 1
    for t in [[{3}, {5}, {3, 5}], [{3, 5}, {3, 7}, {5, 7}], [{3}, {3, 5}, {3, 7}, {3, 5, 7}]]:
        n, moves, want, qs = construction(t, copies=3)
        assert replay(n, moves) == want
        print(f"three copies of {t}: n={n}, q={qs}, live={len(want)}")
    for t in [[4, 6, 8, 9, 12], [2, 4, 6, 12, 18], [6, 12, 18, 24, 36]]:
        n, moves, want, qs = construction_integers(t, copies=2)
        assert replay(n, moves) == want
        print(f"two power-containing copies of {t}: n={n}, q={qs}, live={len(want)}")
    try:
        construction_integers([6, 12, 24, 36])
    except AssertionError as e:
        assert str(e) == "nonconvex target"
    else:
        raise AssertionError("6|18|36 forces 18 live")
    universe = [3, 5, 7, 15, 21, 35, 105]
    good = 0
    for m in range(1, 1 << len(universe)):
        t = {x for i, x in enumerate(universe) if m & (1 << i)}
        feasible = all(c in t for a in t for b in t for c in universe if c % a == 0 and b % c == 0)
        if feasible:
            good += 1
            n, moves, want, _ = construction_integers(t)
            assert replay(n, moves) == want and value(want) == value(t)
    print(f"all {good} convex nonempty three-prime Boolean families replayed")


if __name__ == "__main__":
    check()
