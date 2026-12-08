from fractions import Fraction as F
from itertools import product


def band_check():
    n = 0
    H, L, d0, d1 = F(3), F(20), F(1, 2), F(7, 2)
    for start in range(-20, 60):
        for steps in product((d0, F(2), d1), repeat=5):
            y = F(start, 2)
            hit = {}
            for d in steps:
                k = y // L
                if 0 <= y - k * L <= H:
                    hit[k] = hit.get(k, 0) + 1
                    assert y - (y - d0) == d0
                    assert k * L - d0 <= y - d0 <= y <= k * L + H
                y -= d
            assert all(v <= 1 + H // d0 for v in hit.values())
            assert len(hit) <= 2 + (len(steps) * d1 + H) / L
            n += 1
    return n


def quote_check():
    n = 0
    for D in (1, 2, 3):
        for rs in product((1, 2, 4), repeat=D):
            W, X, z = F(7, 3), F(127), F(1, 5)
            us = [F(1, 3 + i) for i in range(D)]
            gs = [F(4 + i, 5 + i) for i in range(D)]
            bs = [2**r * u / g for r, u, g in zip(rs, us, gs)]
            mul = __import__('math').prod
            R, G, B = mul(us), mul(gs), sum(rs)
            E = z * W * X * R
            S = F(0)
            new = F(0)
            for i in range(D):
                H = sum(2**j * F(1, rs[i] + 1) for j in range(1, rs[i] + 1))
                S += H / gs[i] * mul(bs[:i])
                new += F(1, 2**D) * W * X * 2**sum(rs[:i]) * mul(us[:i]) * H * mul(gs[i+1:])
            assert F(2**B, 2**D) * E + new == F(1, 2**D) * W * X * G * (z * mul(bs) + S)
            n += 1
    return n


if __name__ == "__main__":
    assert 49 * F(1, 100) + 4900 * F(1, 10000) < 1
    assert 18 * 10000 < 49 * 4900
    print(band_check(), "exact phase paths and", quote_check(), "variable-D price identities passed")
