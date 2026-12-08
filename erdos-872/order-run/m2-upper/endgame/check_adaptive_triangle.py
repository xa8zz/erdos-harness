from array import array
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod


def dynamic(n):
    side = n + 1
    plane = side * side
    size = side * plane
    p, s = array("h", [0]) * size, array("h", [0]) * size
    for i, j, k in product(range(side), repeat=3):
        z = i * plane + j * side + k
        if not z:
            continue
        one = []
        if i:
            one.append((plane, 2))
        if j:
            one.append((side, 1))
        if k:
            one.append((1, 1))
        gains = [w + s[z - d] for d, w in one]
        gains.extend(w + v + s[z - d - e] for (d, w), (e, v) in combinations(one, 2))
        p[z] = max(gains)
        s[z] = min(p[z - d] for d, _ in one)
    for m in (8, 16, 32, 64):
        if m > n:
            continue
        for a in (F(1, 2), F(1)):
            z = int(a * m) * plane + m * side + m
            exact_rate = m * (F(5, 4) + F(19, 16) * a)
            assert max(abs(p[z] - exact_rate), abs(s[z] - exact_rate)) <= 2
            print(f"stocks=({int(a*m)},{m},{m}) P={p[z]} S={s[z]} rate={exact_rate}")


def arithmetic():
    pts = (53, 59, 61, 67, 71, 73, 79, 83, 89)
    q, N = 3, min(pts) ** 6 - 1
    lines = []
    for kind, c in product(range(3), range(q)):
        lines.append(frozenset(pts[q * i + j] for i, j in product(range(q), repeat=2)
                               if (i, j, (i - j) % q)[kind] == c))
    candidates = [i | j for i, j in combinations(lines, 2) if i & j]
    assert all(2 * prod(u) <= N for u in candidates)
    assert all(prod(i | j) > N for i, j in combinations(lines, 2) if not i & j)
    assert all(prod(i | j | k) > N for i, j, k in combinations(lines, 3))
    assert all(sum(l <= u for l in lines) == 2 for u in candidates)

    pre, divs = set(), {}
    for u in candidates:
        factors = tuple({2} | u)
        ds = {prod(factors[j] for j in range(len(factors)) if (m >> j) & 1)
              for m in range(1 << len(factors))}
        divs[u] = ds
        pre.update(t for t in ds if t > 1 and all(t % prod(l) for l in lines))

    bound = isqrt(N)
    sieve = bytearray(b"\1") * (bound + 1)
    sieve[:2] = b"\0\0"
    for x in range(2, isqrt(bound) + 1):
        if sieve[x]:
            sieve[x*x::x] = b"\0" * ((bound - x*x) // x + 1)
    small = [i for i in range(2, bound + 1) if sieve[i]]

    def is_prime(v):
        for x in small:
            if x * x > v:
                break
            if v % x == 0:
                return v == x
        return v >= 2

    def next_prime(start, forbidden):
        x = start + (start % 2 == 0)
        while x in forbidden or not is_prime(x):
            x += 2
        return x

    helpers = []
    for t in sorted(pre):
        h = next_prime(N // (2 * t) + 1, set(pts) | {2})
        assert N // 2 < t*h <= N and all((t*h) % prod(l) for l in lines)
        helpers.append(t*h)
    passes, k = [], N // 2 + 1
    for _ in helpers:
        k = next_prime(k, set())
        assert k <= N
        passes.append(k)
        k += 1
    assert len(set(helpers + passes)) == 2 * len(pre)
    assert all(any(h % t == 0 for h in helpers) for t in pre)
    pairs = sum(len(ds) for ds in divs.values())
    for u, ds in divs.items():
        for t in ds - pre - {1}:
            assert any(l <= u and t % prod(l) == 0 for l in lines)
    print(f"q={q}, N={N}: {len(pre)} legal P preparations and {len(passes)} S passes; "
          f"{pairs} divisor/pair incidences")


if __name__ == "__main__":
    arithmetic()
    dynamic(64)
