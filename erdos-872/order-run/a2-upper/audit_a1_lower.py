"""Independent attack on tagged carrier shadows, including cross-suffix threats."""

from itertools import product
from fractions import Fraction
from math import prod
from random import Random


def board(widths, reps, seed):
    rng = Random(seed)
    k = len(widths)
    parts = [[1 << (sum(widths[:i]) + j) for j in range(w)] for i, w in enumerate(widths)]
    masks = [sum(P) for P in parts]
    full = (1 << k) - 1
    tuples = [sum(t) for t in product(*parts)]
    cells = {}
    for I in range(1, full + 1):
        ids = [i for i in range(k) if I >> i & 1]
        h = max((i for i in range(k) if not I >> i & 1), default=-1)
        pivot = ids[0]
        size = 2**max(0, h - pivot)
        for j in range(0, widths[pivot], size):
            for fixed in product(*(parts[i] for i in ids[1:])):
                key = I, j // size, sum(fixed)
                cells[key] = [sum(fixed) | a for a in parts[pivot][j:j+size]]

    def owner(y):
        ids = [i for i in range(k) if y & masks[i]]
        I = sum(1 << i for i in ids)
        p = ids[0]
        assert all((y & masks[i]).bit_count() == 1 for i in ids[1:])
        h = max((i for i in range(k) if not I >> i & 1), default=-1)
        size = 2**max(0, h - p)
        idx = [i for i, a in enumerate(parts[p]) if a & y]
        assert len({i // size for i in idx}) == 1
        return (I, idx[0] // size, y & ~masks[p]), (y & ~masks[p]) | parts[p][idx[0]]

    n_shadow = n_ban = n_cross = 0
    for rep in range(reps):
        if len(tuples) == 8 and rep < 256:
            family = [t for j, t in enumerate(tuples) if rep >> j & 1]
        else:
            family = [t for t in tuples if rng.random() < .62]
        skinny = {e for vals in cells.values() for e in vals if any(e & t == e for t in family)}
        ban1 = set(rng.sample(sorted(skinny), min(len(skinny), rng.randrange(3))))
        ban2 = ban1 | set(rng.sample(sorted(skinny), min(len(skinny), rng.randrange(4))))
        old = {}
        for key, vals in cells.items():
            live = [e for e in vals if e in skinny and not any((e & b) == b for b in ban1)]
            old[key] = 0
            for e in live:
                old[key] |= e
        for key, vals in cells.items():
            viable = [e for e in vals if e in skinny and not any(e & b == b for b in ban2)]
            Z = 0
            for e in viable:
                Z |= e
            y = Z
            while y:
                prior, ban = owner(y)
                assert old[prior] & y == y
                assert prior[0].bit_count() <= key[0].bit_count()
                n_shadow += 1
                rem = 0
                for e in viable:
                    if e & ban != ban:
                        rem |= e
                assert rem & y != y
                n_ban += 1
                if key[0] != prior[0]:
                    n_cross += 1
                y = (y - 1) & Z
    return n_shadow, n_ban, n_cross


def price_check():
    parts = ((11, 13, 17, 19, 23, 29, 31, 37), (41, 43, 47, 53),
             (59, 61, 67, 71), (73, 79))
    tuples = [(t, prod(t)) for t in product(*parts)]
    nt = sorted({v for _, v in tuples})
    count = 0
    for n in nt[::17]:
        for h in range(1, 4):
            for mask in range(1, 1 << h):
                ids = [j for j in range(h) if mask >> j & 1]
                i = min(ids)
                size = 2 ** (h - i)
                eta1 = max(Fraction(parts[i][j + size - 1], parts[i][j]) for j in range(0, len(parts[i]), size))
                counts, expanded = {}, {}
                for t, v in tuples:
                    suffix = t[h + 1:]
                    if Fraction(n, 2) / eta1 < v <= n * eta1:
                        expanded[suffix] = expanded.get(suffix, 0) + 1
                    if n < 2 * v and v <= n:
                        block = parts[i].index(t[i]) // size
                        cell = suffix, tuple(t[j] for j in ids if j != i), block
                        a = counts.setdefault(cell, {})
                        a[t[i]] = a.get(t[i], 0) + 1
                for s in expanded:
                    assert size * sum(max(a.values()) for (ss, _, _), a in counts.items() if ss == s) <= expanded[s]
                    count += 1
    print("suffix-conditioned expanded-shell batch price checks:", count)


if __name__ == "__main__":
    totals = [board([2, 2, 2], 320, 109), board([4, 2, 2], 200, 872),
              board([4, 2, 2, 2], 90, 31), board([8, 3, 2, 2], 35, 97)]
    print("all future-divisor shadows / single-prohibition / strict support checks:",
          *(sum(t[j] for t in totals) for j in range(3)))
    price_check()
