"""Check the tagged batch/shadow invariant against adversarial partial products."""

from fractions import Fraction as Q
from itertools import product
from random import Random


def run(k, widths, rng):
    parts = [[1 << (sum(widths[:i]) + a) for a in range(w)] for i, w in enumerate(widths)]
    masks = [sum(part) for part in parts]
    subsets = range(1, (1 << k) - 1)
    cells = {}
    for s in subsets:
        ii = [i for i in range(k) if s >> i & 1]
        i, h = min(ii), max(j for j in range(k) if j not in ii)
        size = 2 ** max(0, h - i)
        for bb in range(0, widths[i], size):
            block = sum(parts[i][bb:bb + size])
            for vals in product(*(parts[j] for j in ii if j != i)):
                cells[s, bb // size, sum(vals)] = (i, block, k - len(ii))
    keys = list(cells)
    rng.shuffle(keys)
    blocked = []
    closed = set()
    played = [(0, k)]
    opp = []
    threats = []
    # For every support enumerate all choices with one (or sometimes two)
    # primes per coordinate, including damaging same-block combinations.
    for _ in range(400):
        x = 0
        for i in range(k):
            if rng.randrange(2):
                x |= sum(rng.sample(parts[i], rng.randrange(1, min(3, widths[i]) + 1)))
        if x:
            threats.append((x, rng.randrange(k + 2)))

    def divides(a, b):
        return a[0] & ~b[0] == 0 and a[1] <= b[1]

    events = 0
    for key in keys:
        s, _, fixed = key
        i, block, tag = cells[key]
        chosen = [a for a in parts[i] if a & block and not any(e & ~(fixed | a) == 0 for e in blocked)]
        if chosen:
            z = (fixed | sum(chosen), tag)
            assert not any(divides(b, z) for b in opp), (z, opp, key)
            assert not any(divides(p, z) or divides(z, p) for p in played)
            if not any(divides(z, b) for b in opp):
                played.append(z)
        closed.add(key)
        for b in rng.sample(threats, min(15, len(threats))):
            if any(divides(p, b) or divides(b, p) for p in played + opp):
                continue
            opp.append(b)
            events += 1
            x = b[0]
            ids = [j for j in range(k) if x & masks[j]]
            support = sum(1 << j for j in ids)
            if len(ids) == k:
                break
            pivot = min(ids)
            if any((x & masks[j]).bit_count() != 1 for j in ids if j != pivot):
                break
            h = max(j for j in range(k) if j not in ids)
            size = 2 ** max(0, h - pivot)
            pa = [a for a in parts[pivot] if a & x]
            positions = [parts[pivot].index(a) // size for a in pa]
            if len(set(positions)) == 1:
                fixed_b = x & ~masks[pivot]
                if (support, positions[0], fixed_b) not in closed:
                    blocked.append(fixed_b | pa[0])
            break
    return len(cells), events


if __name__ == "__main__":
    rng = Random(872)
    a = b = 0
    for _ in range(220):
        widths = rng.choice([(2, 3), (4, 3, 2), (4, 3, 3, 2)])
        c, d = run(len(widths), widths, rng)
        a += c
        b += d
    for lam, B in [(Q(1, 4), 64), (Q(9, 20), 32)]:
        for h in range(1, 200):
            e = sum(Q(2 ** (j - 1), B**j) * lam ** (h - j - 1) for j in range(1, h))
            assert (lam ** (h - 1) - e) / 2 >= lam**h
    print(f"{a} batch cells, {b} legal adversarial moves; 398 exact induction checks")
