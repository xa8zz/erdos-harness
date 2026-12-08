from fractions import Fraction as F
from itertools import combinations, product


def masks(xs):
    return [s for k in range(1, len(xs) + 1) for s in combinations(xs, k)]


def sigma(xs):
    return sum((min(s) for s in masks(xs)), F(0))


def check():
    n = 0
    for digits in product(((1, F(1, 4)), (2, F(1, 7)), (3, F(1, 9))), repeat=4):
        u = F(1, 512)
        entering = [F(1)]
        for _, v in digits:
            entering.append(entering[-1] * v)
        X = entering[-1] * u
        cap = F(2)
        exact = u / (1 - u)
        for j, (r, v) in enumerate(digits):
            count = 2 * (2**r - 1)
            term = 2 * (2**r - 1)
            for rr, vv in digits[j+1:]:
                count *= 2**rr
                term *= 2**rr * vv
            cap += term
            eta = (1 - v) / r - (F(1, 1000) if r > 1 else 0)
            assert eta > v
            exact += count * X / (eta * entering[j])
        assert exact <= u * cap
        n += 1
    B = [F(3, 5), F(1, 10), F(1, 11)]
    L = [F(1, 32), F(1, 34), F(1, 38)]
    assert sigma(B + L) == sigma(B) + 2**len(B) * sigma(L)
    for last in [F(1, 100), F(1, 200), F(1, 300)]:
        Y = [F(1, 50), F(1, 70), last]
        assert 2**len(Y) * last <= 2 * sigma(Y)
    print(f"{n} exact backward coefficients and mixed minimum-sum identities passed")


if __name__ == "__main__":
    check()
