"""Small actual down/up guard simulations and exact random-partition incidences."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random


def bits(x):
    while x:
        a = x & -x
        yield a
        x ^= a


def subs(mask):
    x = mask
    while x:
        yield x
        x = (x - 1) & mask


def partitions(mask, l):
    if not mask:
        yield ()
        return
    a = mask & -mask
    for part in combinations(bits(mask ^ a), l - 1):
        group = a + sum(part)
        for rest in partitions(mask ^ group, l):
            yield (group, *rest)


def expected(m, l, ff):
    return sum(Q(comb(l, f.bit_count()), comb(m, f.bit_count()))
               for f in ff if f.bit_count() <= l)


def counted(parts, ff):
    hits = lambda s: sum(f & s == f for f in ff)
    return sum(map(hits, parts)), sum(hits(a | b) for a, b in combinations(parts, 2))


def check_expectation(rng):
    count = 0
    for m, l in [(8, 2), (9, 3), (12, 4)]:
        ps = list(partitions((1 << m) - 1, l))
        candidates = [s for s in subs((1 << m) - 1) if 2 <= s.bit_count() <= 6]
        for _ in range(10):
            ff = rng.sample(candidates, rng.randrange(1, 9))
            totals = list(zip(*(counted(g, ff) for g in ps)))
            assert Q(sum(totals[0]), len(ps)) == m // l * expected(m, l, ff)
            assert Q(sum(totals[1]), len(ps)) == comb(m // l, 2) * expected(m, 2 * l, ff)
            count += 1
    return count


def simulate(m, l, old, rng):
    atoms = [1 << i for i in range(m)]
    full = (1 << m) - 1
    direct = list(old)
    down = atoms[:]
    prelude = len(direct)
    candidates = [sum(c) for size in (2, 3, 4) for c in combinations(atoms, size)]
    def ins(s, seq):
        return any(s & g == s for g in seq)
    def up(s):
        return any(s & f == f for f in direct)
    def move(s):
        if ins(s, down):
            return 0
        assert not up(s)
        down.append(s)
        sample = rng.sample(candidates, min(28, len(candidates)))
        available = [t for t in sample if not ins(t, down) and not up(t)]
        if available:
            direct.append(min(available, key=int.bit_count))
        return 1
    def sample_parts():
        p = atoms[:]
        rng.shuffle(p)
        return [sum(p[i:i + l]) for i in range(0, m, l)]
    parts = min((sample_parts() for _ in range(20)),
                key=lambda p: sum(counted(p, old)))
    groups, first = [], 0
    for a in parts:
        left = a
        while left:
            pairs = [sum(list(bits(f))[:2]) for f in direct if f & left == f]
            g = max((s for s in subs(left) if not any(s & f == f for f in pairs)), key=int.bit_count)
            first += move(g)
            groups.append(g)
            left ^= g
    assert sum(groups) == full and all(ins(g, down) for g in groups)
    second = 0
    for a, b in combinations(groups, 2):
        while True:
            holes = []
            for f in direct:
                if f & (a | b) == f:
                    assert f & a and f & b
                    holes.append((f & a & -(f & a)) | (f & b & -(f & b)))
            live = [x | y for x in bits(a) for y in bits(b) if not ins(x | y, down) and x | y not in holes]
            if not live:
                break
            best = max((x | y for x in subs(a) for y in subs(b)
                        if not any(h & (x | y) == h for h in holes)),
                       key=lambda s: sum(s & c == c for c in live))
            assert any(best & c == c for c in live)
            second += move(best)
    missing = sum(not ins(x | y, down) for x, y in combinations(atoms, 2))
    assert missing <= sum(counted(parts, old)) + len(direct) - prelude
    assert all(not up(g) for g in down)
    return missing, first, second


def main():
    rng = Random(235789)
    n = check_expectation(rng)
    results = []
    for i in range(30):
        m, l = 16, 4
        atoms = [1 << j for j in range(m)]
        old = [sum(rng.sample(atoms, rng.randrange(2, 6))) for _ in range(3 + i % 10)]
        results.append(simulate(m, l, old, rng))
    print("exact all-partition incidence expectations:", n, "adversarial legal endpoints:", len(results))
    print("maximum missing pairs and maximum stage moves:", tuple(map(max, zip(*results))))


if __name__ == "__main__":
    main()
