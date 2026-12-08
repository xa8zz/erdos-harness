from fractions import Fraction as F
from itertools import product


def check():
    gamma, U = F(1, 20), F(1, 128)
    E = (F(23, 100), F(22, 100))
    t = sum(E)
    delta = min(abs(sum(s * x for s, x in zip(sig, E)))
                for sig in product((-1, 0, 1), repeat=2) if any(sig))
    W = F(1, 50)
    assert W < (1 - 2 * t) / 4 and gamma * W * U < delta / 2
    cases = hits = 0
    for i in range(1, 21):
        w = W * i / 20
        z = (F(13, 25), 1 - t - w - F(13, 25))
        assert z[1] > 0
        for sig in product((-1, 0, 1), repeat=4):
            b = sum(s * x for s, x in zip(sig, E))
            a, c = sig[2:]
            for q in [F(j, 32) for j in range(-32, 33)]:
                if a != c:
                    assert max(abs(a - q), abs(c - q)) >= F(1, 2)
                    assert abs(a - c) >= 1
                elif a:
                    assert abs(b + a * (1 - t) + (q - a) * w) > gamma * w * U
                elif b and abs(b + q * w) <= gamma * w * U:
                    assert abs(q) >= delta / (2 * W)
                    hits += 1
                cases += 1
    assert hits
    print(f"{cases} exact strip-slope and constant-branch cases passed ({hits} pinned-small hits)")


if __name__ == "__main__":
    check()
