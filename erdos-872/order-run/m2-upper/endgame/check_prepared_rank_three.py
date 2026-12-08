from fractions import Fraction as f
from decimal import Decimal as D, localcontext
from itertools import combinations, product
from math import prod


W = (10, 17, 4, 11, 9, 8)
EDGES = tuple(combinations(range(4), 2))
TRI = tuple(tuple(EDGES.index(e) for e in combinations(S, 2))
            for S in combinations(range(4), 3))


def actions():
    out = {(0,) * 6}
    for i in range(6):
        for k in (1, 2):
            out.add(tuple(k if i == j else 0 for j in range(6)))
    for types in TRI:
        for bits in product((0, 1), repeat=3):
            out.add(tuple(dict(zip(types, bits)).get(i, 0) for i in range(6)))
    return out


def excess(p, c):
    return sum((w - q) * n for w, q, n in zip(W, p, c))


def isprime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    d = n - 1
    k = 0
    while d % 2 == 0:
        d //= 2
        k += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        y = pow(a, d, n)
        if y in (1, n - 1):
            continue
        for _ in range(k - 1):
            y = y * y % n
            if y == n - 1:
                break
        else:
            return False
    return True


def check_integer_board(a, b):
    N = 10**64
    claimed_primes = set()

    def pool(exponent):
        with localcontext() as ctx:
            ctx.prec = 80
            minimum = int(D(10) ** (64 * D(exponent.numerator) / D(exponent.denominator))) + 1
        out = []
        for p in range(minimum, 2 * minimum):
            if p not in claimed_primes and p % 2 and isprime(p):
                claimed_primes.add(p)
                out.append(p)
                if len(out) == 2:
                    return tuple(out)
        raise AssertionError((exponent, minimum))

    bases = list(map(pool, a))
    pads = [None] * len(b)
    for i in sorted(range(len(b)), key=b.__getitem__):
        pads[i] = pool(b[i])
    stock = [set(prod(names) for names in product(bases[i], bases[j], pads[e]))
             for e, (i, j) in enumerate(EDGES)]
    all_slots = set.union(*stock)
    s_pre = {prod(ps) for ps in pads}
    required = []
    for e, (i, j) in enumerate(EDGES):
        for p, z in product(bases[i], pads[e]):
            required.append((p, z, *bases[j]))
        for p, z in product(bases[j], pads[e]):
            required.append((p, z, *bases[i]))
    for tri in TRI:
        ids = sorted({i for e in tri for i in EDGES[e]})
        for xs in product(*(bases[i] for i in ids), *(pads[e] for e in tri)):
            required.append(xs)
    even_prep = set()
    for names in required:
        x = prod(names)
        assert x <= N and all(x % s for s in s_pre)
        for k in range(1, len(names)):
            for fs in combinations(names, k):
                d = prod(fs)
                if not any(d % slot == 0 for slot in all_slots):
                    while d <= N // 2:
                        d *= 2
                    even_prep.add(d)
    assert all(y % s and s % y for y in even_prep for s in s_pre)
    assert all(y % t and t % y for y in even_prep | s_pre for t in all_slots)
    assert all(y % prod(names) and prod(names) % y
               for y in even_prep | s_pre for names in required)
    visible = set()
    options = [(None, *ps) for ps in pads]
    for counts in product(range(3), repeat=4):
        if sum(counts) > 3:
            continue
        aa = prod(bases[i][q] for i, k in enumerate(counts) for q in range(k))
        for picks in product(*options):
            x = aa * prod(p for p in picks if p is not None)
            if x <= N:
                visible.add(tuple(sum(x % s == 0 for s in ss) for ss in stock))
    assert visible == actions()
    bad_carrier = bases[0][0] * prod(bases[1]) * prod(pads[0])
    assert bad_carrier <= N and sum(bad_carrier % s == 0 for s in stock[0]) == 4
    assert any(bad_carrier % s == 0 for s in s_pre)
    print("literal tagged integers:", len(all_slots),
          "physical buffered donor carriers:", len(required))
    print("incomparable old pad-pair blockers:", len(s_pre),
          "even guard preparations:", len(even_prep))
    print("all literal designated actions:", len(visible),
          "(unprepared four-slot capture blocked)")


def main():
    a = [f(s) for s in (".2885", ".2900", ".2921", ".2943")]
    t = f(".602")
    b = [t - a[i] - a[j] for i, j in EDGES]
    assert len(set(a + b)) == 10
    for (i, j), z in zip(EDGES, b):
        x = (a[i], a[j], z)
        assert sum(x) == t
        assert all(sum(s * z for s, z in zip(signs, x)) != 0
                   for signs in product((-1, 0, 1), repeat=3) if any(signs))
    assert 4 * min(a) > 1 > 3 * (max(a) + max(b))
    shapes = set()
    for base in product(range(4), repeat=4):
        for pads in product(range(2), repeat=6):
            counts = tuple(base[i] * base[j] * pads[k]
                           for k, (i, j) in enumerate(EDGES))
            cost = sum(s * k for s, k in zip(a, base)) + sum(s * k for s, k in zip(b, pads))
            if cost <= 1:
                shapes.add(counts)
    assert shapes == actions()
    p = (f(85, 12), f(34, 3), f(8, 3), f(33, 4), f(37, 6), f(16, 3))
    u = (f(20, 3), 0, f(8, 3), f(95, 12), f(41, 6), f(16, 3))
    v = (f(43, 6), 0, f(8, 3), f(25, 3), f(6), f(16, 3))
    q = tuple(f(34, 3) if i == 1 else (2 * u[i] + 9 * v[i]) / 11 for i in range(6))
    for c in shapes:
        assert excess(p, c) <= max((p[i] for i, n in enumerate(c) if n), default=0)
        assert excess(q, c) <= q[1]
        if c[1] == 0:
            for price in (u, v):
                assert excess(price, c) <= max((price[i] for i, n in enumerate(c) if n), default=0)
    assert sum(p) - sum(q) == f(1, 66)
    print("rank-3 common total:", t, "distinct costs:", len(a + b))
    print("exact rank-3 resource actions:", len(shapes))
    print("static/adaptive certified prices:", sum(p), sum(q), "gap:", sum(p) - sum(q))
    check_integer_board(a, b)


if __name__ == "__main__":
    main()
