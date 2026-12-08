"""Directed upper integrals for every positive prime/dimer full-clone witness."""

from fractions import Fraction as F


def ceil(x):
    return -(-x.numerator // x.denominator)


def upper_power(h, n, L):
    low, high = 0, L
    threshold = L ** 8 * h ** 3
    while low < high:
        mid = (low + high) // 2
        if mid ** 8 * n ** 3 < threshold:
            low = mid + 1
        else:
            high = mid
    return F(low, L)


def bounds(n=3072, L=10 ** 12):
    assert n % 12 == 0
    P = D = 0
    for h in range(1, n // 2 + 1):
        lo, hi = F(h - 1, n), F(h, n)
        w = upper_power(h, n, L)
        P += ceil(L * w / (n * (1 - hi)))
        if hi > F(1, 3):
            continue
        if hi <= F(1, 4):
            width, ab = hi / 2, F(1, 2) * (F(1, 2) - hi)
        else:
            width, ab = (1 - 3 * lo) / 2, hi * (1 - 2 * hi)
        D += ceil(L * w * width / (n * ab))
    assert F(3 * P + 9 * D, 2 * L) < F(24, 25)
    assert F(P + 2 * D, L) < F(57, 100)
    return P, D, L


if __name__ == "__main__":
    p, d, L = bounds()
    print("single and dimer u-weighted masses <=", p, d, "over", L)
    print("integral of 2^r u/2 <=", p + 2 * d, "over", L)
    print("integral of 3^r u/2 <=", 3 * p + 9 * d, "over", 2 * L)
