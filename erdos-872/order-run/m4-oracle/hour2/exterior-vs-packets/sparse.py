#!/usr/bin/env python3
"""An actual legal compound attack, until the scaled packet schedule ends."""

import json
from math import gcd, prod

from fixtures import Fixture, all_subsets
from packets import Planner


def prime_u64(x):
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % x == 0:
            continue
        z = pow(a, d, x)
        if z in (1, x - 1):
            continue
        for _ in range(s - 1):
            z = z * z % x
            if z == x - 1:
                break
        else:
            return False
    return True


def band_at(n, d):
    lo = 2
    while True:
        hi = 13 * lo // 10
        while hi * hi >= n * lo:
            hi -= 1
        if d <= hi:
            return lo, hi
        lo = hi + 1


class SparseGame:
    def __init__(self, fixture):
        self.f = fixture
        self.history = []
        self.live_targets = set(fixture.targets)

    def move(self, x, role):
        assert 2 <= x <= self.f.n
        for y in self.history:
            if y % x == 0 or x % y == 0:
                if role == "packet":
                    return y
                raise AssertionError(("illegal sparse reply", x, y))
        self.history.append(x)
        removed = sorted(t for t in self.live_targets if t % x == 0 or x % t == 0)
        self.live_targets.difference_update(removed)
        return x, role, x in self.f.targets, 0, removed


def adversary(f, d, treatment):
    g, p = SparseGame(f), Planner(f)
    coprime_to = 2 * prod(f.small_primes) * prod(f.qs)
    filler = f.n // 2 + 1
    s_moves = []

    def next_filler():
        nonlocal filler
        while gcd(filler, coprime_to) != 1:
            filler += 1
        x = filler
        filler += 1
        return x

    while (event := p.root.step(lambda x: g.move(x, "packet"))) is not None:
        if not s_moves:
            w = next_filler()
            x = d if treatment else w
            if treatment:
                assert event[0] == 8
            role = "exterior_high" if treatment else "neutral"
        else:
            x, role = next_filler(), "neutral"
        s_moves.append(x)
        reply = g.move(x, role)
        p.observe(reply, True)
    assert len(p.live) == len(g.live_targets)
    stats = dict(
        actual_plies=len(g.history),
        played_targets=len(set(g.history) & f.targets.keys()),
        targets_still_physically_live=len(g.live_targets),
        first_P=str(g.history[0]),
        first_S=str(g.history[1]),
        direct_exterior_deaths=sum(v for (r, _, k), v in p.dead_by_stage.items()
                                   if r == "exterior_high" and k == "killed"),
        compound_prohibitions=p.exposures["exterior_high", "prephase_compound", "events"],
        live_target_incidence=p.exposures["exterior_high", "prephase_compound", "live_incidence"],
        forbidden=[list(x) for x in sorted(p.forbidden)],
    )
    p.parts.cache_clear()
    return stats


def experiment():
    ps = []
    x = (1 << 51) + 1
    while len(ps) < 28:
        if prime_u64(x):
            ps.append(x)
        x += 2
    q = (1 << 607) - 1
    low = 65537
    n = 5 * low * ps[-1] * q // 4
    assert q**3 > n**2 and log2_ratio(low, ps[0]) > 2
    f = Fixture(n, "sparse-q", 0, ((low,), tuple(ps)),
                [(low, a, q) for a in ps], packets=((1,), (8, 8, 12)))
    factors = ps[16:25]
    d = prod(factors)
    assert d * d > n and d**100 < n**79 and d * max(factors) <= n
    lo, hi = band_at(n, d)
    assert all(not (n * lo * lo < d * z * hi * hi <= n * hi * hi)
               for z in [1] + [prod(c) for c in all_subsets(factors)])
    assert all(t % d for t in f.targets)
    treatment, control = adversary(f, d, True), adversary(f, d, False)
    assert treatment["compound_prohibitions"] == 1 and treatment["direct_exterior_deaths"] == 0
    assert treatment["live_target_incidence"] == 1 and treatment["played_targets"] == 27
    assert control["played_targets"] == 28
    return dict(N=str(n), N_bits=n.bit_length(), q=str(q), target_count=len(f.targets),
                exterior_move=str(d), exterior_bits=d.bit_length(), factors=factors,
                band=(str(lo), str(hi)), treatment=treatment, control=control)


def log2_ratio(a, b):
    from math import log
    return log(b) / log(a)


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
