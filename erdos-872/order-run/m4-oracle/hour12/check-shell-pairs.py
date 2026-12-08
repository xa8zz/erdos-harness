from bisect import bisect_right
from math import isqrt, log


def prime_list(n):
    values = bytearray(b"\1")*(n+1)
    values[0:2] = b"\0\0"
    for j in range(2, isqrt(n)+1):
        if values[j]:
            values[j*j::j] = b"\0"*((n-j*j)//j+1)
    return [i for i, yes in enumerate(values) if yes]


def root(n, k):
    a, b = 0, 1
    while b**k <= n:
        b *= 2
    while b-a > 1:
        mid = (a+b)//2
        if mid**k <= n:
            a = mid
        else:
            b = mid
    return a


def bins(values):
    out = []
    for x in values:
        if not out or 16*x > 17*out[-1][0]:
            out.append([x, x, 1])
        else:
            out[-1][1] = x
            out[-1][2] += 1
    return out


def census(n):
    primes = prime_list(root(n**16, 25))
    lo = primes[bisect_right(primes, root(n**9, 25)):bisect_right(primes, root(n**11-1, 25))]
    hi = primes[bisect_right(primes, root(n**14, 25)//2):]
    w = sum(bisect_right(hi, n//p)-bisect_right(hi, n//(2*p)) for p in lo)
    lower = upper = 0
    low_bins, high_bins = bins(lo), bins(hi)
    for low, high, size in low_bins:
        for l, h, sz in high_bins:
            a, b = low*l, high*h
            if 2*b > n and a <= n:
                upper += size*sz
            if 2*a > n and b <= n:
                lower += size*sz
    assert lower <= w <= upper
    assert lo[0]*lo[1]*lo[2] > n
    assert lo[-1]*lo[-2] <= n
    assert hi[0]*hi[1] > n
    if n < 200_000:
        assert w == sum(n < 2*p*q <= 2*n for p in lo for q in hi)
        all_primes = prime_list(n)
        dummies = all_primes[bisect_right(all_primes, n//2):]
        assert len(dummies) >= len(lo)+len(hi)
        carriers = set()
        pts = set(lo) | set(hi)
        for p in pts:
            exponent = (n//p).bit_length()-1
            carrier = p << exponent
            assert n < 2*carrier <= 2*n and carrier not in carriers
            assert sum(carrier % q == 0 for q in pts) == 1
            assert carrier not in dummies
            carriers.add(carrier)
    return len(lo), len(hi), w, lower, upper, w*log(n)/n


def all_semiprimes(n):
    primes = prime_list(n//2)
    low = primes[:bisect_right(primes, isqrt(n))]
    w = sum(bisect_right(primes, n//p)-max(i, bisect_right(primes, n//(2*p)))
            for i, p in enumerate(low))
    cutoff = root(n, 4)
    retained = sum(bisect_right(primes, n//p)-bisect_right(primes, n//(2*p))
                   for p in low if p <= cutoff)
    if n < 200_000:
        direct = {p*q for i, p in enumerate(low) for q in
                  primes[max(i, bisect_right(primes, n//(2*p))):bisect_right(primes, n//p)]}
        assert w == len(direct)
        assert n < 2*min(direct) <= 2*max(direct) <= 2*n
    assert 0 <= retained <= w
    return w, retained


if __name__ == "__main__":
    print("N, low/high primes, upper-shell pairs, certified inside/outside bin counts, W log(N)/N")
    for n in (99_991, 10**6, 10**8, 10**10, 10**12):
        print(n, *census(n))
    print("limiting W log(N)/N:", log(88/63)/2)
    print("all top-half semiprimes and quarter-power retained stock:")
    for n in (99_991, 10**6, 10**7):
        print(n, *all_semiprimes(n))
