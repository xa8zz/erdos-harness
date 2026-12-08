"""Exact threshold and common-potential checks; no simulated limiting exponent."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod
from random import Random


@cache
def worst(x, y, b, h, pturn):
    if x == 0:
        return 0
    if not pturn:
        choices = [worst(x, y, b, h, True), worst(x - 1, y, b, h, True)]
        if y:
            choices.append(worst(x, y - 1, b, h, True))
        return min(choices)
    if x + y < h:
        # The strategy may give up on the residual and lose everything.
        return 0
    ys = h - min(x, h)
    return min(j + worst(x - j, y - b + j, b, h, False)
               for j in range(max(0, b - ys), min(b, x, h) + 1))


def raw_thresholds():
    ncase = 0
    for n in range(1, 31):
        for x in range(n + 1):
            for b in range(1, min(7, n) + 1):
                for h in range(b, min(b + 4, n) + 1):
                    for opening in (True, False):
                        score = worst(x, n - x, b, h, opening)
                        assert score * (b + 1) >= b * (x - h)
                        ncase += 1
    return ncase


def subtypes(f):
    return [s for k in range(1, len(f) + 1) for s in combinations(f, k)]


def test_common(rng):
    # The last two types have equal total cost but neither donor uses
    # the other's bins. The target tuple's singleton projection is shared.
    costs = (5, 20, 24, 31, 35)
    families = [(0, 1, 4), (0, 2, 3)]
    m = 4
    w = {f: {z: Q(rng.randrange(21)) for z in product(range(m), repeat=3)} for f in families}
    types = set(s for f in families for s in subtypes(f))
    stage = lambda s: sum(costs[i] for i in s)
    assert all(len({stage(s) for s in subtypes(f)}) == len(subtypes(f)) for f in families)
    beta = {s: Q(b, b + 1) for s in types for b in [rng.randrange(1, 5)]}
    tracked = {f: set(w[f]) for f in families}
    initial = sum(sum(w[f].values()) * prod(beta[s] for s in subtypes(f)) for f in families)
    prev = initial
    loss = Q()
    for val in sorted({stage(s) for s in types}):
        active = {s: {} for s in types if stage(s) == val}
        for f in families:
            current = [s for s in subtypes(f) if stage(s) == val]
            if not current:
                continue
            s = current[0]
            discount = prod(beta[x] for x in subtypes(f) if stage(x) > val)
            for z in tracked[f]:
                projection = tuple(z[f.index(i)] for i in s)
                d = active[s]
                d[projection] = d.get(projection, Q()) + discount * w[f][z]
        owners = {s: set() for s in active}
        # Worst legal response in the highest h, against a greedy S
        # adversary switching between current microtypes.
        phase_loss = Q()
        for s, slots in active.items():
            if slots:
                b = int(beta[s] / (1 - beta[s]))
                phase_loss += (b + 2) * beta[s] * max(slots.values())
        while any(active.values()):
            candidates = [(w0, s, z) for s, slots in active.items() for z, w0 in slots.items()]
            _, s, z = max(candidates)
            del active[s][z]
            if not active[s]:
                continue
            b = int(beta[s] / (1 - beta[s]))
            h = b + 2
            ordered = sorted(active[s], key=active[s].get, reverse=True)
            drops = ordered[:h][-b:]
            for z in drops:
                owners[s].add(z)
                del active[s][z]
        for f in families:
            for s in owners.keys() & set(subtypes(f)):
                tracked[f] = {z for z in tracked[f] if tuple(z[f.index(i)] for i in s) in owners[s]}
        nxt = sum(sum(w[f][z] for z in tracked[f]) *
                  prod(beta[s] for s in subtypes(f) if stage(s) > val) for f in families)
        assert nxt >= prev - phase_loss
        loss += phase_loss
        prev = nxt
    assert prev >= initial - loss


if __name__ == "__main__":
    rng = Random(722011)
    for _ in range(90):
        test_common(rng)
    print("exact adversarial threshold states:", raw_thresholds(), "mixed-weight common potentials:", 90)
