"""Actual prime-product endpoint histories and the two-block joint-shadow invariant."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import log, prod
from sympy import nextprime, primerange


def primes_at(bits, n):
    p, result = 2**bits, []
    for _ in range(n):
        p = int(nextprime(p))
        result.append(p)
    return result


def powerset(xs):
    for k in range(len(xs) + 1):
        yield from combinations(xs, k)


def floor_scaled_log(x, pivot, K):
    g = int(log(x) / log(pivot) / float(K))
    left = x**K.denominator
    while pivot ** ((g + 1) * K.numerator) <= left:
        g += 1
    while pivot ** (g * K.numerator) > left:
        g -= 1
    return g


def top_multiple(x, n):
    v = x << ((n // x).bit_length() - 1)
    assert n // 2 < v <= n and not v % x
    return v


def geometry():
    a, s, r = Q(199, 1000), Q(251, 125), Q(67, 50)
    small_slack = lambda A: Q(201, 200) * (1 + 2 * A) * (1 - 1 / s) - (1 + A) / s - A / 2
    assert min(small_slack(Q(0)), small_slack(a)) > Q(5, 1000)
    assert 1 - (1 + a) / r - a / 2 > Q(5, 1000)
    W0, D0, W1, D1 = 14, 13, 12, 11
    assert W0 - D0 + 1 == W1 - D1 + 1 == 2
    return small_slack(Q(0)), small_slack(a), 1 - (1 + a) / r - a / 2


def endpoint_replay():
    low = [23, 29, 31]
    small = primes_at(31, 72)
    big = primes_at(69, 6)
    outer_s = primes_at(570, 4)
    outer_r = primes_at(1220, 2)
    n = 11 * prod(max(q) for q in [low, small, big, outer_s, outer_r]) // 10
    inner_x = n // (outer_s[0] * outer_r[0])
    K0, Kr = Q(251, 125), Q(67, 50)
    A = log(inner_x)
    for s, r, a in [
        (log(outer_s[-1]), log(outer_r[-1]), A),
        (log(small[-1]), log(big[-1]), log(max(low))),
    ]:
        assert a / s < .199 and r / s >= 1.005 * (1 + 2 * a / s) and (r + a) / s < 4.995
    q, h = outer_s[0], outer_r[0]
    old = [(), (q,), (h,)]
    raw = set([q, h, q * h])
    windows = {}
    for g, bins, tail_fixed in product(old, [low, small], [(), (big[0],)]):
        f = prod(g + tail_fixed)
        step_x, stepK = (n // h, Kr) if g == (h,) else (n, K0)
        D = 1 + floor_scaled_log(step_x, bins[-1], stepK)
        W = floor_scaled_log(n // f, bins[-1], Q(1))
        starts = range(0, len(bins), D)
        vals = [f * prod(bins[j : j + W]) for j in starts]
        assert all(y <= n for y in vals)
        raw.update(vals)
        windows[g, bins[0], tail_fixed] = vals
    raw.update(big)
    raw.update(prod(g) * big[0] for g in old)
    raw.discard(1)
    actual = {top_multiple(y, n) for y in raw}
    assert len(actual) == len(raw)
    modeled = set(low + small + big + outer_s + outer_r + [2])
    neutral = [int(v) for v in primerange(41, 20000) if v not in modeled][: len(raw)]
    assert len(neutral) == len(raw)
    for S in neutral:
        assert all(v % S for v in actual)
    assert all(v > n // 2 for v in actual)
    assert len(set(neutral)) == len(neutral)

    k = int(log(inner_x) / log(small[-1]) - .005)
    assert k == 3
    high_cases = coatom_divisors = 0
    for start in range(0, len(small), k + 1):
        group = small[start : start + k + 1]
        if len(group) < k + 1:
            continue
        for erased in range(k + 1):
            got = group[:erased] + group[erased + 1 :]
            C = q * h * prod(got)
            assert C <= n
            for g in old:
                vals = windows[g, small[0], ()]
                for cut in powerset(got):
                    if not cut:
                        continue
                    e = prod(g) * prod(cut)
                    assert not C % e and any(v % e == 0 for v in vals)
                    coatom_divisors += 1
            high_cases += 1
    low_cases = 0
    for fixed in ((), (big[0],)):
        for pivot in [low, small]:
            if fixed and pivot == small:
                continue
            W = floor_scaled_log(inner_x // prod(fixed), pivot[-1], Q(1))
            for start in range(len(pivot)):
                cut = pivot[start : start + W]
                if not cut:
                    continue
                for g in old:
                    e = prod(g + fixed) * prod(cut)
                    assert any(v % e == 0 for v in windows[g, pivot[0], fixed])
                    low_cases += 1
    return n.bit_length(), len(actual), len(neutral), high_cases, coatom_divisors, low_cases


def row_exchange():
    from random import Random
    rng = Random(872)
    cases = 0
    for _ in range(600):
        p, q, m, g = rng.randint(3, 7), rng.randint(2, 8), rng.randint(3, 8), rng.randint(1, 5)
        per, groups = p - 1, list(range(g))
        retained_p = [(a, x) for a in groups for x in rng.sample(range(p), per)]
        row_weights = [max(0, rng.randrange(-10, 60)) for _ in range(2 * q)]
        pairs = sorted(range(2 * q), key=row_weights.__getitem__, reverse=True)
        retained_q = [rng.choice(pairs[j : j + 2]) for j in range(0, 2 * q, 2)]
        assert 2 * sum(row_weights[y] for y in retained_q) >= sum(row_weights) - max(row_weights)
        costs = [rng.randrange(30) for _ in range(m)]
        actual = sum(costs) * len(retained_p) * len(retained_q)
        gross = sum(costs) * p * g * 2 * q
        assert 2 * p * actual == per * gross
        cases += 1
    return cases


if __name__ == "__main__":
    print("corrected rational span slacks (small endpoints; large worst):", geometry())
    print("actual endpoint (bits, top requests, neutral legal replies, high groups, "
          "all missing-high divisors, arbitrary later windows):", endpoint_replay())
    print("signed sorted rows and gross Cartesian exchanges:", row_exchange())
