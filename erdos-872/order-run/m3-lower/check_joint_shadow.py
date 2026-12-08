"""Finite checks of the heterogeneous joint-shadow potential, including stops."""

from collections import Counter
from itertools import combinations, product
from math import exp
from random import Random


def affine(q, seed):
    rng = Random(seed)
    out = set()
    for slope in range(q + 1):
        for off in range(q):
            line = [x + q * ((slope * x + off) % q) for x in range(q)]
            if slope == q:
                line = [off + q * y for y in range(q)]
            rng.shuffle(line)
            out.update(tuple(sorted(line[i:i + 2])) for i in range(0, q - 1, 2))
    return sorted(out)


def edge(X, Y):
    return tuple([("x", X, y) for y in Y] + [("y", x, Y) for x in X] + [("xy", X, Y)])


def potential(edges, who):
    gain, phi = Counter(), 0.0
    for e in edges:
        if any(who.get(v) == -1 for v in e):
            continue
        live = [v for v in e if v not in who]
        mass = 2.0 ** -len(live)
        phi += mass
        for v in live:
            gain[v] += mass
    return phi, gain


def run(q, seed):
    rng = Random(seed)
    xs, ys = affine(q, 41), affine(q, 43)
    raw = [(X, Y, edge(X, Y)) for X, Y in product(xs, ys)]
    tests = [[e for _, _, e in raw]]
    for _ in range(6):
        V = {(x, y) for x, y in product(range(q * q), repeat=2) if rng.random() < .85}
        tests.append([e for X, Y, e in raw if all((x, y) in V for x, y in product(X, Y))])
    for y in range(q * q):
        tests.append([(("x", X, y),) for X in xs])
    for x in range(q * q):
        tests.append([(("y", x, Y),) for Y in ys])
    vertices = sorted({v for e in tests[0] for v in e}, key=str)
    degs = [Counter(v for e in E for v in e) for E in tests]
    for d in degs[:7]:
        for v in d:
            d[v] = 1 if v[0] == "xy" else q + 1
    co = Counter(p for e in tests[0] for p in combinations(e, 2))
    assert max(co.values()) == 1
    for (u, v), c in co.items():
        assert c <= (degs[0][u] + degs[0][v]) / q
    rates = [.25 / max(d.values(), default=1) for d in degs]
    Phi0 = [potential(e, {})[0] for e in tests]
    reserves, who, steps = [0.0] * len(tests), {}, 0

    def read():
        states = [potential(e, who) for e in tests]
        weights = [exp(lam * (p0 - st[0]) - res) / len(tests)
                   for lam, p0, st, res in zip(rates, Phi0, states, reserves)]
        return weights, [g for _, g in states]

    def touch(v):
        for i, (d, lam) in enumerate(zip(degs, rates)):
            h = d[v]
            reserves[i] += lam * h / q + 2 * (lam * h) ** 2

    while len(who) < len(vertices):
        w, gains = read()
        live = [v for v in vertices if v not in who]
        value = {v: sum(a * lam * g[v] for a, lam, g in zip(w, rates, gains)) for v in live}
        u = max(live, key=value.get)
        who[u] = 1
        touch(u)
        live.remove(u)
        if live:
            mate = ("x", u[1], 1 - u[2]) if u[0] == "x" and u[2] in (0, 1) else None
            v = mate if mate in live else max(live, key=value.get) if steps % 3 else rng.choice(live)
            who[v] = -1
            touch(v)
        after = read()[0]
        assert sum(after) <= sum(w) + 2e-13
        for E in tests:
            unopened = sum(all(who.get(v) != -1 for v in e) for e in E)
            assert potential(E, who)[0] <= unopened
        steps += 1
    won = sum(all(who[v] == 1 for v in e) for e in tests[0])
    return len(vertices), len(raw), len(tests), steps, won


if __name__ == "__main__":
    for s in (872, 873, 874):
        print(s, *run(3, s), "vertices, tuples, tests, paired checks, all-P tuples")
