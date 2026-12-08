"""Exact finite checks for the pre-draft prime phase."""

from fractions import Fraction
from itertools import combinations


def subgroup_transition():
    checks = 0
    for k in range(2, 6):
        for nums in combinations(range(1, 11), k):
            a = [Fraction(v, 20) for v in nums]
            total = sum(a)
            if total > 1:
                continue
            full = (1 << k) - 1
            mass = [sum((x for i, x in enumerate(a) if mask >> i & 1), Fraction(0))
                    for mask in range(full + 1)]
            price = [Fraction(1) / (1 + val) for val in mass]
            price[full] = Fraction(1) / ((1 + min(a)) * (1 + total - min(a)))
            for unclaimed in range(full + 1):
                for selected in range(full):
                    gain = price[unclaimed & ~selected] - price[unclaimed]
                    assert gain <= price[unclaimed] * mass[unclaimed & selected]
                    checks += 1
    print("exact all-proper-subset transitions:", checks)


if __name__ == "__main__":
    subgroup_transition()
