from fractions import Fraction as F
from itertools import product


def check_swap():
    sizes = [F(4), F(15), F(37), F(1)]
    offsets = [F(1, 200), F(1, 300), F(1, 500), F(1, 700)]
    e = [a + t for a, t in zip(sizes, offsets)]
    sib = [a + t for a, t in zip([15, 4, 37, 1], offsets)]
    assert sum(e) == sum(sib)
    count = 0
    for sig in product((-1, 0, 1), repeat=4):
        inp = sum(z * x for z, x in zip(sig, sib))
        slopes = []
        for i, j in product(range(4), repeat=2):
            d = F(1, 13111)
            shifted = sib[:]
            shifted[i] += d
            shifted[j] -= d
            assert sum(shifted) == sum(e)
            out = sum(z * x for z, x in zip(sig, shifted))
            slopes.append((out - inp) / d)
        assert any(slopes) == (len(set(sig)) > 1)
        assert max(map(abs, slopes)) == max(sig) - min(sig)
        if len(set(sig)) == 1:
            assert inp == sum(z * x for z, x in zip(sig, e))
        count += 1
    return count


def check_differences():
    R = [F(1, 100), F(1, 11000), F(1, 2000000), F(1, 400000000)]
    a = F(1, 5000000000)
    count = 0
    for sig in product((-1, 0, 1), repeat=3):
        def value(r):
            return sum(s * (r[i] - r[i + 1]) for i, s in enumerate(sig))
        for i in range(1, 3):
            after = R[:]
            after[i] += a
            assert (value(after) - value(R)) / a == sig[i] - sig[i - 1]
            count += 1
    return count


if __name__ == "__main__":
    print(check_swap(), "virtual signed modes and", check_differences(),
          "fixed-output absolute-gap slopes passed")
