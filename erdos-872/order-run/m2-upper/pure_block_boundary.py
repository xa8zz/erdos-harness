from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod
from random import Random


def constant():
    terms = [Q((2 * k) ** k, 2 ** (k - 1) * prod(2**i - 1 for i in range(1, k)))
             for k in range(1, 16)]
    return sum(terms) + terms[-1]


@cache
def clone(atoms, cap):
    if not atoms:
        return 1
    first, *rest = atoms
    return max((k * clone(tuple(rest), cap - k * first)
                for k in range(1, 1 + (cap - sum(rest)) // first)), default=0)


def offers(atoms, cap):
    leaves = {}
    for r in range(1, len(atoms) + 1):
        for ids in combinations(range(len(atoms)), r):
            b = clone(tuple(atoms[i] for i in ids), cap)
            leaves[ids] = Q(b, b + 1)
    return leaves


def check(atoms, cap, cut):
    outer = prod(offers(atoms[:cut], cap).values())
    child = prod(offers(atoms[cut:], cap - sum(atoms[:cut])).values())
    all_leaves = offers(atoms, cap)
    ratio = prod(all_leaves.values()) / (outer * child)
    mixed = prod(w for ids, w in all_leaves.items()
                 if any(i >= cut for i in ids) and any(i not in ids for i in range(cut)))
    assert mixed == ratio <= 1
    boundary = 0
    raw = 0
    R = cap
    for i in range(cut):
        tail = atoms[i + 1:]
        suff = sum(atoms[cut:])
        for k in range(1, len(tail) + 1):
            for subset in combinations(range(len(tail)), k):
                if max(subset) + i + 1 < cut:
                    continue
                face = tuple(tail[j] for j in subset)
                b = clone(face, R)
                raw += Q(1, b)
                assert Q(1, b) <= (2 * k) ** k * prod(Q(a, R) for a in face)
        boundary += Q(suff, R)
        R -= atoms[i]
    assert raw <= constant() * boundary and boundary <= 1
    return ratio


def main():
    c = constant()
    assert 84 < c < 85
    rng = Random(23072)
    ratios = []
    for cap in [41, 81, 127, 243, 511]:
        for _ in range(55):
            R, atoms = cap, []
            while R > 1:
                j = rng.randint(R // 2 + 1, max(R // 2 + 1, 3 * R // 4))
                atoms.append(j)
                R -= j
            for cut in range(1, len(atoms)):
                ratios.append(check(tuple(atoms), cap, cut))
    print(f"rational C enclosure: {float(c):.12f} < 85; exact block factorisations: {len(ratios)}")
    print(f"smallest actual ideal mixed survival in this finite sample: {float(min(ratios)):.9f}")


if __name__ == "__main__":
    main()
