#!/usr/bin/env python3
"""Exact endpoint arithmetic; independent fixed-law check on a regenerated WORK."""

import argparse
from fractions import Fraction as F
from functools import cache
from math import factorial, isqrt
from pathlib import Path


C = F(".602")
L = 10**14
Q = 10**9
MS = 10**16
S = 10**25
N = 10**35


def ceil(n, d):
    return -(-n // d)


def ratio_log(n, d):
    assert d <= n <= 2 * d
    den = n + d
    xl, xu = S * (n - d) // den, ceil(S * (n - d), den)
    a, b = xl, xu
    lo, hi = 0, 0
    for k in range(1, 76, 2):
        lo += 2 * a // k
        hi += ceil(2 * b, k)
        a = a * xl * xl // S**2
        b = ceil(b * xu * xu, S**2)
    assert 18 * S < 8 * 77 * 3**77
    return lo, hi + 1


LOG2 = ratio_log(2, 1)


@cache
def log_int(n):
    assert n > 0
    k = n.bit_length() - 1
    lo, hi = ratio_log(n, 2**k)
    return lo + k * LOG2[0], hi + k * LOG2[1]


def matrix(path):
    with path.open() as fp:
        return [list(map(int, line.split())) for line in fp]


def category_bucket(j):
    if j < 128:
        return True, j // 2
    if j < 256:
        return False, 2 * ((j - 128) // 4)
    if j < 288:
        return False, 8 * ((j - 256) // 4)
    return False, 8 * ((j - 288) // 2)


def category_size(j):
    if j < 128:
        return 1, F((j + 1)**3, 2*128**3)
    if j < 256:
        return 2, F((j - 128)//4 + 1, 96)
    if j < 288:
        return 3, F((j - 256)//4 + 1, 32)
    k = (j - 288)//2 + 1
    return 4, F(k, 32+k)


def law(work, hi):
    header, *policy = matrix(work / "policy")
    mass, *prices = matrix(work / "result.cost")
    [bonus] = matrix(work / "bonus")
    assert header == [64, 0, 128, 32, 4, 4, 8, 2, 2, 8, 2]
    assert len(policy) == 512 and len(prices) == 8 and len(bonus) == len(mass) == 304
    assert min(mass) > 0 and min(bonus) >= 0
    assert all(len(row) == 304 and min(row) >= 0 for row in policy + prices)
    totals = [sum(row) for row in policy]
    assert min(totals) > 0
    likelihood = [log_int(m)[0] + c * (S // L) - log_int(MS)[1] - LOG2[1]
                  for m, c in zip(mass, bonus)]
    transition, reward = [], []
    d1, d2, d3 = [], [], []
    limits = [category_size(j) for j in range(304)]
    drift_parts = [(3**r * ceil(S*u.numerator, u.denominator),
                    2**r * (isqrt(S**2*u.numerator//u.denominator)+1),
                    r*LOG2[1] + log_int(u.numerator)[1]-log_int(u.denominator)[0])
                   for r, u in limits]
    for s, row in enumerate(policy):
        old_kind, old_bucket = s // 256, s // 4 % 64
        lag = old_bucket // 16
        dst = [0] * 512
        total = totals[s]
        c = prices[4 * old_kind + lag]
        a = b1 = b2 = b3 = 0
        for j, w in enumerate(row):
            if not w:
                continue
            prime, bucket = category_bucket(j)
            dst[(256 if prime else 0) + 4 * bucket + lag] += w
            a += w * (likelihood[j] + log_int(total)[0] - log_int(w)[1] - c[j] * (S // Q))
            x1, x2, x3 = drift_parts[j]
            b1 += w*x1
            b2 += w*x2
            b3 += w*(x3+c[j]*(S//Q))
        assert sum(dst) == total
        transition.append([(j, w) for j, w in enumerate(dst) if w])
        reward.append(a // total)
        d1.append(ceil(b1,total))
        d2.append(ceil(b2,total))
        d3.append(ceil(b3,total))
    maxima = list(map(max,(d1,d2,d3)))
    assert maxima[0] < S and maxima[1] < S and maxima[2] < 0
    print("all-row drift uppers in 1e-14 units", *(ceil(v*L,S) for v in maxima))

    states = {j for row in transition for j, _ in row}
    assert 256 in states
    seen = {256}
    while True:
        nxt = seen | {j for s in seen for j, _ in transition[s]}
        if nxt == seen:
            break
        seen = nxt
    assert seen == states
    for s, row in enumerate(policy):
        lag = s // 4 % 64 // 16
        assert row[0] > 0 and dict(transition[s])[256 + lag] >= row[0]
        assert dict(transition[256 + lag])[256] >= policy[256 + lag][0]
    delta = min(F(row[0], n) for row, n in zip(policy, totals)) ** 2

    def move(x):
        y = [0] * 512
        for s, row in enumerate(transition):
            for j, w in row:
                y[j] += x[s] * w // totals[s]
        defect = N - sum(y)
        assert 0 <= defect < sum(map(len, transition))
        y[256] += defect
        return y, defect

    x = [0] * 512
    x[256] = N
    for _ in range(120):
        x, _ = move(x)
    y, e = move(x)
    z, f = move(y)
    residual = sum(abs(a - b) for a, b in zip(x, z)) + 2 * (e + f)
    error = F(residual, N) / delta
    assert error < F(1, 10**24)

    slope_num, seen_mass = [0] * 304, [0] * 304
    prime_counter = 0
    with (work / "fine").open() as fp:
        count = int(next(fp))
        assert count == 2_148_096
        seen = 0
        for line in fp:
            j, ul, uh, *atoms, w = map(int, line.split())
            assert 0 <= ul < uh <= Q // 2 and 0 < w and len(atoms) == 8
            if j < 128:
                i = prime_counter
                den = 2 * 4096**3
                assert ul == Q * i**3 // den and uh == ceil(Q * (i + 1)**3, den)
                assert j == i // 32
                a = log_int(den)[1] - 3 * log_int(i)[0] if i else log_int(den)[1] + ceil(500 * S, 199)
                prime_counter += 1
            else:
                a = log_int(Q)[1] - log_int(ul)[0] if ul else log_int(10**64)[1]
            slope_num[j] += w * a
            seen_mass[j] += w
            seen += 1
        assert seen == count and prime_counter == 4096 and seen_mass == mass
    slope_cat = [ceil(a, m) for a, m in zip(slope_num, mass)]
    slope = [ceil(sum(a * w for a, w in zip(slope_cat, row)), total)
             for row, total in zip(policy, totals)]
    amp = max(F(MS * w, n * m) for row, n in zip(policy, totals) for w, m in zip(row, mass))
    density = sum(F(2**(r*r), factorial(r-1)) for r in range(1, 5))
    correction = amp * F(4, 10**16) * density / (1 - C - F(1, 4))

    def expectation(values):
        return F(sum(a * b for a, b in zip(values, x)), S * N)

    gain = expectation(reward) - error * F(max(map(abs, reward)), S)
    upper = expectation(slope) + error * F(max(slope), S) + correction
    g, d = 97339641076 if hi else 94941418874, 319937273165581
    assert gain >= F(g, L) and upper <= F(d, L)
    exact_endpoint = C - F(gain, upper)
    claimed = C - F(g, d)
    print("stationary minorization", delta)
    print("stationary L1 error <", F(1, 10**24))
    print("gain lower, slope upper in 1e-14 units", (gain*L).__floor__(), (upper*L).__ceil__())
    print("claimed upper endpoint", claimed, "independent check", exact_endpoint <= claimed)


def endpoints(upperlog, cliplog):
    A = F(1999911484, Q)
    assert A < 2
    if upperlog:
        assert read_bounds(upperlog) == [A]
        print("standard upper transfer stdout matched")
    t = F(1, 60000)
    assert A.numerator**59999 * 21 < 2**60000 * A.denominator**59999
    print("strict standard floor", F(".601"), "with right-neighborhood witness", F(".601") + t * F(".299"))
    for g, test, expected in [(94941418874, ".6018", F(96253648513402881, 159968636582790500)),
                              (97339641076, ".601696", F(96252449402301881, 159968636582790500))]:
        d = 319937273165581
        u = C - F(g, d)
        assert u == expected
        margin = F(g, L) - (C - F(test)) * F(d, L)
        assert margin > 0
        print("positive at", test, 2 + 2 * margin, "endpoint", u)
    positive704 = 2 + F(2, L)*(94941418874-(C-F(".601704"))*319937273165581)
    assert positive704 == F(12500029998252123503, 6250000000000000000)
    numerators = [2000807132, 2000563880, 2000319185, 2000074367, 1999890681, 1999707111, 1999584805]
    if cliplog:
        assert read_bounds(cliplog) == [F(n, Q) for n in numerators]
        print("clipped upper transfer stdout matched")
    a, b = F(".60102"), F(".60122")
    v, w = numerators[-1], numerators[0]
    s = F(2 * Q - v, w - v)
    assert 0 < s < 1 and (1 - s) * v + s * w == 2 * Q
    assert a + s * (b - a) == F(36736300627, 61116350000)
    t = F(3397, 10000)
    assert a + t * (b - a) == F(".60108794")
    assert v**6603 * w**3397 < (2*Q)**10000
    print("conditional on the two clipped transfer bounds: exact strict Hölder floor", a + t * (b - a))


def read_bounds(path):
    return [F(line.split()[-1]) for line in path.read_text().splitlines()
            if "directed upper pressure <=" in line]


def range_standard(path):
    sa, sb, sp, sc = 10**10, 50000, 10**7, 10**12
    with path.open() as fp:
        nf, ng, nt, nr, mode = map(int, next(fp).split())
        assert (nf, ng, nt, nr, mode) == (29961, 3584, 640, 139264, 5)
        low = [0] * nf
        for _ in range(nr):
            j, g, t, r, u, *a, mass = map(int, next(fp).split())
            assert len(a) == 4 and r in (1,2) and mass > 0 and 0 <= u <= Q//2
            low[j] += mass
        ny, nz = map(int, next(fp).split())
        assert ny < 0 and nz > 0
        n = int(next(fp))
        assert n == 1598
        for _ in range(n + 2):
            next(fp)
        high = 0
        for _ in range(-ny * nz):
            row = list(map(int, next(fp).split()))
            assert len(row) == n + 12 and min(row) >= 0
            high = max(high, sum(row[:6]))
        assert not fp.read().strip()
    low = sum(ceil(sa * z, MS) for z in low)
    massbound = low + ceil(sa * high, sc)
    assert F(massbound, sa) < F(16, 5)

    assert F(65, 32)**5 > F(3, 5)**5 * 20**2
    hi = F(101, 100)*F(massbound, sa)
    lo = F(99, 100)*F(3, 5)
    ratio = hi/lo
    top = ceil(ratio.numerator**10 * 10**8, ratio.denominator**10) + 1
    assert F(10**8)/ratio**10 > 1
    assert 1 < top < 3*10**15
    assert sa * sb * sp % sc == 0
    assert massbound*sb*sp*top + sb*sp < 2**128
    assert (massbound*top+1)*Q + sa*top < 2**128
    print("standard integer range: unweighted row cap", F(massbound,sa), "witness cap", top)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--upper-log", type=Path)
    parser.add_argument("--clip-log", type=Path)
    parser.add_argument("--standard-law", type=Path)
    parser.add_argument("--high-law", type=Path)
    parser.add_argument("--standard-input", type=Path)
    args = parser.parse_args()
    endpoints(args.upper_log, args.clip_log)
    if args.standard_law:
        law(args.standard_law, False)
    if args.high_law:
        law(args.high_law, True)
    if args.standard_input:
        range_standard(args.standard_input)
