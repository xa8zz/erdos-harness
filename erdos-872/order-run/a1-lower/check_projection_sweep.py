"""Check the phase charging inequality, then replay entire Cartesian sweeps."""

from itertools import combinations, product
from math import prod
from random import Random


def phase_check(r):
    for _ in range(5000):
        n = r.randrange(1, 51)
        b = r.randrange(1, 8)
        w = [r.randrange(1, 20) for _ in range(n)]
        old = set(r.sample(range(n), r.randrange(n + 1)))
        shield = set(old)
        lost = set()
        initial = sum(w)
        cap = max(w)
        oldw = sum(w[i] for i in old)
        while avail := set(range(n)) - shield - lost:
            for i in avail:
                w[i] = r.randrange(w[i] + 1)
            pick = set(r.sample(sorted(avail), r.randrange(min(b, len(avail)) + 1)))
            shield |= pick
            avail -= pick
            if avail:
                lost.add(max(avail, key=lambda i: w[i]))
        assert (b + 1) * sum(w[i] for i in shield) <= b * initial + oldw + b * cap


def grid(r, sizes, flexible):
    k = len(sizes)
    parts = [[(i, a) for a in range(n)] for i, n in enumerate(sizes)]
    atoms = sum(parts, [])
    points = [frozenset(x) for x in product(*parts)]
    mass = set(range(len(points)))
    past = []
    killed = []
    phases = [
        (prod(sizes[i] for i in ii), ii)
        for j in range(1, k) for ii in combinations(range(k), j)
    ]
    for _, ii in sorted(phases):
        j = len(ii)
        b = 2 ** (k - j) if flexible else 1
        cells = [frozenset(x) for x in product(*(parts[i] for i in ii))]
        by = {d: {i for i in mass if d <= points[i]} for d in cells}
        cap = prod(sizes) // len(cells)
        shield = {d for d in cells if any(d <= c for c in past)}
        old = sum(len(by[d]) for d in shield)
        initial = len(mass)
        while True:
            if flexible:
                carrier = frozenset(r.sample(atoms, r.randrange(1, k + 1)))
            elif mass:
                carrier = points[r.choice(sorted(mass))]
            else:
                break
            if not any(c <= carrier for c in killed):
                past.append(carrier)
                new = {d for d in cells if d <= carrier}
                assert len(new) <= b
                shield |= new
            avail = [d for d in cells if d not in shield and by[d] & mass]
            if not avail:
                break
            d = max(avail, key=lambda x: len(by[x] & mass))
            killed.append(d)
            mass -= by[d]
        assert (b + 1) * len(mass) <= b * initial + old + b * cap


if __name__ == "__main__":
    rng = Random(872)
    phase_check(rng)
    for _ in range(100):
        sizes = rng.choice([(2, 3), (2, 3, 5), (2, 2, 3, 4)])
        grid(rng, sizes, rng.choice([False, True]))
    print("5,000 weighted phase and 100 full-grid sweep checks passed")
