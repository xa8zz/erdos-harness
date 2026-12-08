from fractions import Fraction as F
from itertools import product


def replay():
    n = wrong = 0
    donors = tuple(product(range(2), repeat=3))
    for saved in product((F(0), F(1, 2), F(1)), repeat=4):
        prior = sum(1 - s for s in saved)
        small_before = {x for x, w in enumerate(saved) if w < F(1, 2)}
        censored_before = sum(2 * i + j in small_before for i, j, _ in donors)
        assert F(censored_before, 2) <= 2 * prior
        for prep in product((0, 1), repeat=4):
            small_after = {x for x, w in enumerate(saved)
                           if prep[x] * w < F(1, 2)}
            false_cull = sum(2 * i + j in small_after for i, j, _ in donors)
            wrong += F(false_cull, 2) > 2 * prior
            eligible = [(i, j, k) for i, j, k in donors
                        if 2 * i + j not in small_before and prep[2 * i + j]]
            credited = sum(F(saved[2 * i + j], 2) for i, j, _ in eligible)
            assert credited == sum(s * a for x, (s, a) in enumerate(zip(saved, prep))
                                   if x not in small_before)
            assert credited >= F(len(eligible), 4)
            n += 1
    return n, wrong


if __name__ == "__main__":
    n, wrong = replay()
    print(n, "exact entry/preparation lifts;", wrong,
          "incorrect final-culling bills exceed the prior debit")
