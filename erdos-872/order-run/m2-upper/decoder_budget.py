from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from sys import argv

from independent_budget import partitions, liftable, capacity


def superedge(e):
    s = 0
    for a in sorted(e):
        if a <= s:
            return False
        s += a
    return True


def smooth(e, m):
    x = sorted(e, reverse=True)
    rest = m
    for i, a in enumerate(x):
        k = len(x) - i
        if a * k <= rest:
            return Q(prod(x[i:]) * k**k, rest**k)
        rest -= a
    raise ValueError((e, m))


def search(m):
    decoder = 0
    peak = [Q()] * 6
    witness = [None] * 6
    for donor in partitions(m):
        mult = Counter(donor)
        layers = defaultdict(list)
        for r in range(1, len(mult) + 1):
            for e in combinations(mult, r):
                isgood = superedge(e)
                if not isgood and r != 3:
                    continue
                k = prod(mult[a] for a in e)
                val = smooth(e, m) * k if isgood else Q(27 * prod(e) * k, m**3)
                prime = Q(k, m // e[0]) if r == 1 else val
                pair = Q(k,capacity(e,m)) if r==2 else prime
                layers[sum(e)].append((e, isgood, val, prime, pair))
        for t, entries in layers.items():
            a = sum(v for _, ok, v, _, _ in entries if ok)
            c = sum(v for _, _, v, _, _ in entries)
            d = sum(p for _, _, _, p, _ in entries)
            e = sum(p for _, ok, _, p, _ in entries if ok)
            joint = sum(p for _, _, _, _, p in entries)
            low3 = sum(p for ed, _, _, _, p in entries if len(ed)<=3)
            assert a <= 1
            decoder += 1
            for j, vv in enumerate((a, c, d, e, joint, low3)):
                if vv > peak[j] or witness[j] is None:
                    peak[j] = vv
                    witness[j] = donor, t, [(ed, str(v if j < 2 else p if j < 4 else o))
                                            for ed, ok, v, p, o in entries if
                                            (j in (1,2,4,5) or ok) and (j!=5 or len(ed)<=3)]
    print(m, decoder, 'decoder / plus other triples / plus integer primes / decoder+integer primes / plus integer pairs / lower ranks only',
          [str(p) for p in peak])
    for i, p in enumerate(peak):
        if p > 1:
            print(i, witness[i], 'generic', liftable([set(e) for e, _ in witness[i][2]]))


if __name__ == "__main__":
    for arg in argv[1:] or ['15', '22', '28']:
        search(int(arg))
