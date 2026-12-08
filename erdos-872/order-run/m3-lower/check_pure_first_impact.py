from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod


def subset_counts():
    checks = 0
    for n in range(1, 9):
        for shape in (tuple(range(1, n + 1)), (1,) * n, (1,) * (n - 1) + (99,)):
            for denom in (288, 577, 2000):
                total = F(1, denom)
                ys = [total * w / sum(shape) for w in shape]
                for h in (0, 1, 4, 11, 37, 200, 1000):
                    cash = F()
                    for k in range(1, n + 1):
                        count = sum(prod(t) for t in combinations(ys, k))
                        assert count <= total**k / factorial(k)
                        bill = (8 * (h + k)) ** k * count
                        term = (144 * total) ** k * F(6, 5) ** h
                        assert bill <= term
                        cash += bill
                    assert 2**h * cash <= 288 * 3**h * total
                    checks += 1
    return checks


def histories():
    count = 0
    for ranks in product(range(1, 4), repeat=4):
        for resets in product((F(1, 6), F(1, 9)), repeat=4):
            domains = list(zip(ranks, resets)) + [(1, F(1, 1000))]
            rprev = F(1)
            state = F()
            deltas = []
            for r, u in domains:
                t = (1 - u) / r
                assert t > u
                state = 3**r * u / t + 3**r * u * state
                deltas.append(t * rprev)
                rprev *= u
            explicit = F()
            for j, delta in enumerate(deltas):
                h = sum(r for r, u in domains[j:])
                gamma = rprev / delta
                assert gamma <= F(1, 288)
                explicit += 3**h * gamma
            assert explicit == state
            count += 1
    return count


if __name__ == "__main__":
    print("exact integrated subset-family bounds", subset_counts())
    print("ancestral budgets with a final shield", histories())
