#!/usr/bin/env python3
"""Independent factorization replay for native legality, targets, and slot attribution."""

import argparse
from array import array
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
from math import isqrt
from pathlib import Path

from fixtures import Fixture
from run import ROLES


def spf_to(n):
    spf = array("I", [0]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if not spf[p]:
            for i in range(p * p, n + 1, p):
                if not spf[i]:
                    spf[i] = p
    return spf


def factors_and_divisors(x, spf):
    ds = [1]
    squarefree = True
    while x > 1:
        p = spf[x] or x
        x //= p
        old = ds[:]
        ds.extend(d * p for d in old)
        power = p
        while x % p == 0:
            squarefree = False
            x //= p
            power *= p
            ds.extend(d * power for d in old)
    return ds, squarefree


def cone(x, ds, n, spf):
    r = 0
    for d in ds:
        if d <= 1 or d * (spf[d] or d) <= n:
            continue
        if not r or d < r:
            r = d
    return r


def band_bounds(n, cutoff):
    bounds = []
    lo = 2
    while lo <= cutoff:
        hi = min(cutoff, 13 * lo // 10)
        while hi * hi >= n * lo:
            hi -= 1
        bounds.append((lo, hi))
        lo = hi + 1
    return bounds


def admissible_ext(n, ds, squarefree, d, bands, spf):
    if not squarefree or d < 2 or d > bands[-1][1] or cone(d, ds, n, spf):
        return False
    lo, hi = next((lo, hi) for lo, hi in bands if lo <= d <= hi)
    return all(not (n * lo * lo < d * z * hi * hi <= n * hi * hi) for z in ds)


def offered_targets(f, cutoff, spf, bands):
    n = f.n
    offered = {}
    counts = Counter()
    roots = set()
    for x in f.targets:
        ds, _ = factors_and_divisors(x, spf)
        r = cone(x, ds, n, spf)
        roots.add(r)
        counts["root_prime_cover"] += r > isqrt(n) and not spf[r]
        lo = hi = False
        for d in ds:
            if d <= 1 or d > cutoff or d == x:
                continue
            if d not in offered:
                rs, squarefree = factors_and_divisors(d, spf)
                offered[d] = [] if admissible_ext(n, rs, squarefree, d, bands, spf) else None
            if offered[d] is not None:
                offered[d].append(x)
                lo |= d <= isqrt(n)
                hi |= d > isqrt(n)
        counts["exterior_low_cover"] += lo
        counts["exterior_high_cover"] += hi
    above = {d: ts for d, ts in offered.items() if d > isqrt(n) and ts is not None}
    counts["exterior_high_cover_slots"] = len(above)
    counts["target_root_cones"] = len(roots)
    return counts, above


def verify_one(trace, n, f, game, expected_roles, spf, bands, offers):
    dead = bytearray(n + 1)
    targets = set(f.targets)
    role_counts = defaultdict(Counter)
    with Path(str(trace) + ".slots").open() as stream:
        receipt = {int(d): (int(i), int(y), role, int(before), int(after), bool(int(exact)))
                   for i, d, y, role, before, after, exact in csv.reader(stream)}
    remaining = n - 1
    side = game["starter"]
    prev_band = -1
    offered_done = set()
    exact_labels, exterior_hits = set(), []
    with trace.open() as stream:
        for ply, row in enumerate(csv.reader(stream), 1):
            x, role, band, chain, exact, upper, live_chain = map(int, row)
            assert 2 <= x <= n and not dead[x], (trace, ply, x)
            assert ("P" if role <= 1 else "S") == side, (trace, ply, role)
            side = "P" if side == "S" else "S"
            ds, squarefree = factors_and_divisors(x, spf)
            if role in (2, 3, 4):
                assert band >= prev_band
                prev_band = band
            if role == 2:
                assert cone(x, ds, n, spf) == x
            if role in (3, 4):
                assert admissible_ext(n, ds, squarefree, x, bands, spf)
                assert (x > isqrt(n)) == (role == 4)
                assert game["variant"] == "full" or role != 4
            removed = [d for d in ds if d > 1 and not dead[d]]
            removed.extend(d for d in range(2 * x, n + 1, x) if not dead[d])
            target_losses = targets.intersection(removed)
            actual_upper = sum(d > n // 2 for d in removed)
            assert (len(target_losses), x in target_losses, actual_upper, len(targets)) == (
                chain, bool(exact), upper, live_chain,
            ), (trace, ply, x, row, target_losses)
            if exact:
                exact_labels.add(x)
            if role == 4:
                exterior_hits.extend((ply, x, t) for t in sorted(target_losses) if t != x)
            of_interest = [d for d in removed if d in offers]
            for d in of_interest:
                inc = targets.intersection(offers[d])
                exp = (ply, x, ROLES[role], len(inc), len(inc - target_losses), bool(exact))
                assert receipt[d] == exp, (trace, d, receipt[d], exp)
                offered_done.add(d)
            for d in removed:
                dead[d] = 1
            remaining -= len(removed)
            targets.difference_update(target_losses)
            sums = role_counts[ROLES[role]]
            sums["moves"] += 1
            sums["targets_removed"] += chain
            sums["shell_removed"] += upper
            sums["chain_exact"] += exact
            sums["target_positive_moves"] += chain > 0
            sums["shell_positive_moves"] += upper > 0
    assert not remaining and not targets and offered_done == receipt.keys() == offers.keys()
    assert ply == int(game["plies"])
    for role, values in expected_roles.items():
        for k, v in values.items():
            assert role_counts[role][k] == v, (trace, role, k)
    return ply, exact_labels, exterior_hits


def verify_n(out, n, games, roles, q_cap):
    spf = spf_to(n)
    fs, identities, moves = {}, {}, 0
    for g in games:
        family, cutoff = g["family"], int(g["worker_cutoff"])
        if family not in fs:
            f = Fixture(n, family, q_cap)
            bands = band_bounds(n, cutoff)
            counts, offers = offered_targets(f, cutoff, spf, bands)
            fs[family] = (f, bands, counts, offers)
        f, bands, counts, offers = fs[family]
        for k, v in counts.items():
            assert v == int(g[k]), (g, k, v)
        key = (family, n, g["starter"], g["variant"])
        trace = out / f"{family}-{n}-{g['starter']}-{g['variant']}.trace"
        p, es, hits = verify_one(trace, n, f, g, roles[key], spf, bands, offers)
        identities[key] = es, hits
        moves += p
        print(f"{n} {family} {g['starter']}/{g['variant']}: {p:,} plies verified", flush=True)
    return moves, identities


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("out", type=Path)
    ap.add_argument("--q-cap", type=int, default=192)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--hits", type=Path, help="write verified target labels of actual above-square-root kills")
    cfg = ap.parse_args()
    games = defaultdict(list)
    roles = defaultdict(dict)
    keys = ("family", "N", "starter", "variant", "role")
    with (cfg.out / "games.csv").open() as stream:
        for row in csv.DictReader(stream):
            games[int(row["N"])].append(row)
    with (cfg.out / "roles.csv").open() as stream:
        for row in csv.DictReader(stream):
            k = (row["family"], int(row["N"]), row["starter"], row["variant"])
            roles[k][row["role"]] = {x: int(y) for x, y in row.items() if x not in keys}
    with ProcessPoolExecutor(max_workers=cfg.jobs) as pool:
        tasks = [pool.submit(verify_n, cfg.out, n, gs, roles, cfg.q_cap) for n, gs in games.items()]
        results = [job.result() for job in tasks]
    total = sum(v for v, _ in results)
    identities = {k: item for _, d in results for k, item in d.items()}
    if cfg.hits:
        with cfg.hits.open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(("family", "N", "starter", "ply", "move", "target", "played_in_control"))
            for key in sorted(identities):
                family, n, starter, variant = key
                if variant != "full":
                    continue
                exact, hits = identities[key]
                control, _ = identities[family, n, starter, "control"]
                for ply, x, t in hits:
                    writer.writerow((family, n, starter, ply, x, t, t in control))
                if exact != control:
                    print(f"{family} {n} {starter}: {len(control-exact)} control-only targets, "
                          f"{len(exact-control)} full-only, "
                          f"{sum(t in control for _, _, t in hits)}/{len(hits)} verified hits played in control")
    print(f"{sum(map(len, games.values()))} complete native games; {total:,} independently verified plies")


if __name__ == "__main__":
    main()
