#!/usr/bin/env python3
"""Independent endpoint-closure replay and a slow small-board policy oracle."""

import argparse
from array import array
from concurrent.futures import ProcessPoolExecutor
from math import floor, isqrt, log
from pathlib import Path
import csv
import subprocess

from analyze import raw


def factors(x, spf):
    while x > 1:
        p = spf[x] or x
        yield p
        x //= p


def proper(x, spf):
    ds = [1]
    for p in factors(x, spf):
        ds += [p * d for d in ds]
    return ds[1:-1]


class Arithmetic:
    def __init__(self, n, B):
        self.n, self.B = n, B
        self.spf = array("I", [0]) * (n + 1)
        for p in range(2, isqrt(n) + 1):
            if not self.spf[p]:
                for x in range(p * p, n + 1, p):
                    if not self.spf[x]:
                        self.spf[x] = p
        self.rank = bytearray(n + 1)
        self.valid = bytearray(n + 1)
        self.edges = 0
        self.vertices = 0
        ps = []
        for x in range(2, n + 1):
            p = self.spf[x] or x
            q = x // p
            if p > B and (q == 1 or self.rank[q] and q % p):
                rank = 1 + self.rank[q]
                self.rank[x] = rank
                self.valid[x] = 1
                self.edges += (1 << rank) - 2
                self.vertices += 1
                if rank == 1:
                    ps.append(x)
        self.isolated = sum(p * next(q for q in ps if q != p) > n for p in ps) if len(ps) > 1 else len(ps)

    def multiples(self, x):
        return range(3 * x, self.n + 1, 2 * x)

    def verify(self, path, starter, capture=False, snapshots=None):
        live = self.valid[:]
        color = bytearray(self.n + 1) if capture else None
        edges, remaining, score = self.edges, self.vertices, 0
        state = 14695981039346656037
        ply = S = 0
        with Path(path).open() as stream:
            for row in csv.reader(stream):
                if row[0] == "tail":
                    _, who, nleft, bank, value = row
                    assert who == starter and not edges, (path, row, edges)
                    assert (int(nleft), int(bank), int(value)) == (remaining, score, score + (remaining + (who == "P")) // 2)
                    assert next(stream, None) is None
                    return ply, int(value), color
                who, x, removed, live_after, bank, n_edges = row
                x, removed, live_after, bank, n_edges = map(int, (x, removed, live_after, bank, n_edges))
                assert who == starter and live[x] and edges, (path, row, ply)
                ds = proper(x, self.spf)
                if who == "P":
                    assert not live[3 * x::2 * x].count(1), (path, ply, x, "not maximal")
                    gone = [x] + [d for d in ds if live[d]]
                    edges -= sum(live[3 * d::2 * d].count(1) for d in gone)
                    score += len(gone)
                else:
                    if snapshots is not None and S in snapshots:
                        minima = {x for x, keep in enumerate(live) if keep and not any(live[d] for d in proper(x, self.spf))}
                        interacting = {x for x in minima if live[3 * x::2 * x].count(1)}
                        isolates = minima - interacting
                        listed, wanted_hash = snapshots[S]
                        expected = interacting | ({min(isolates)} if isolates else set())
                        assert expected == listed and state == wanted_hash, (path, S)
                    S += 1
                    assert not any(live[d] for d in ds), (path, ply, x, "not minimal")
                    gone = [x] + [y for y in self.multiples(x) if live[y]]
                    edges -= sum(sum(live[d] for d in proper(y, self.spf)) for y in gone)
                for y in gone:
                    live[y] = 0
                    if color is not None:
                        color[y] = 1 if who == "P" else 2
                remaining -= len(gone)
                assert (len(gone), remaining, score, edges) == (removed, live_after, bank, n_edges), (path, ply, row)
                state = ((state ^ (x * 2 + (who == "S"))) * 1099511628211) & ((1 << 64) - 1)
                ply += 1
                starter = "S" if who == "P" else "P"
        raise AssertionError((path, "missing compressed tail"))


class Slow:
    def __init__(self, n, B, policy, tie):
        ar = Arithmetic(n, B)
        self.labels = tuple(i for i, x in enumerate(ar.valid) if x)
        self.ds = {x: {d for d in self.labels if d < x and x % d == 0} for x in self.labels}
        self.us = {x: {t for t in self.labels if t > x and t % x == 0} for x in self.labels}
        self.n, self.spf = n, ar.spf
        self.ticket = self.fresh(set(self.labels))
        self.cash = policy == "cash"
        self.sign = -1 if tie == "reverse" else 1

    def fresh(self, live):
        out = {}
        for x in live:
            ds_live = self.ds[x] & live
            if self.us[x] & live or not ds_live:
                continue
            bands = {}
            for d in sorted(ds_live):
                bands.setdefault(int(log(d) / log(1.3)), []).append(d)
            v = 1_000_000.
            for ds in bands.values():
                if len(ds) == 1:
                    gamma = 1.
                    for i, p in enumerate(factors(ds[0], self.spf), 1):
                        gamma *= i * log(p) / log(self.n)
                    v *= 1 / (1 + min(1., gamma))
            out[x] = floor(v + .5)
        return out

    def pick(self, live, who):
        U = {x: len(self.us[x] & live) for x in live}
        D = {x: len(self.ds[x] & live) for x in live}
        if who == "P":
            opts = [x for x in live if D[x] and not U[x]]
            def score(x):
                w = sum(U[d] ** 2 for d in self.ds[x] & live)
                return (D[x], w, self.sign * x) if self.cash else (w, D[x], self.sign * x)
        else:
            opts = [x for x in live if U[x] and not D[x]]
            def score(x):
                w = sum(self.ticket.get(t, 0) for t in self.us[x] & live)
                return (w, U[x], -self.sign * x)
        return max(opts, key=score, default=None)

    def play(self, live, x, who):
        assert x in live
        assert not ((self.us[x] if who == "P" else self.ds[x]) & live)
        gone = ((self.ds[x] if who == "P" else self.us[x]) | {x}) & live
        return live - gone, len(gone)

    def complete(self, live, who, bank, forced=0):
        i = 0
        proxies = []
        first_p = 0
        first_bank = 0
        first_S_size = 0
        while x := (forced if not i and forced else self.pick(live, who)):
            live, count = self.play(live, x, who)
            if not i and who == "S":
                first_S_size = count
            if i == 1 and who == "P":
                first_p, first_bank = x, count
            bank += count if who == "P" else 0
            who = "S" if who == "P" else "P"
            i += 1
            if i in (2, 8, 32):
                proxies.append(2 * bank + len(live) if self.pick(live, who) else 2 * (bank + (len(live) + (who == "P")) // 2))
        end = bank + (len(live) + (who == "P")) // 2
        return end, first_p, first_bank, first_S_size, tuple(proxies + [2 * end] * (3 - len(proxies)))

    def check(self, starter, data):
        grouped = {}
        for row in data:
            grouped.setdefault(row["S_turn"], []).append(row)
        live, who, bank, ix = set(self.labels), starter, 0, 0
        while x := self.pick(live, who):
            if who == "S" and ix in grouped:
                for r in grouped.pop(ix):
                    assert r["coupon_move"] == x
                    end, p, pb, s, phi = self.complete(live, who, bank, r["move"])
                    expected = (r["score"], r["P_reply"], r["P_banked"], r["S_removed"],
                                (r["phi2"], r["phi8"], r["phi32"]))
                    assert (end, p, pb, s, phi) == expected, (starter, r, (end, p, pb, s, phi))
            live, removed = self.play(live, x, who)
            if who == "P":
                bank += removed
            else:
                ix += 1
            who = "S" if who == "P" else "P"
        assert not grouped


def check_small(bin_path, scratch):
    total = 0
    matches = 0
    for n in (29, 53, 79, 120, 185):
        for B in (2, 3):
            for policy in ("shield", "cash"):
                for tie in ("label", "reverse"):
                    p = scratch / "small.csv"
                    with p.open("w") as stream:
                        subprocess.run([bin_path, str(n), str(B), "both", policy, tie, "exhaust"],
                                       check=True, stdout=stream)
                    rows = [r for k, r in raw(p) if k == "reply"]
                    m = Slow(n, B, policy, tie)
                    for s in "PS":
                        m.check(s, [r for r in rows if r["starter"] == s])
                    total += len(rows)
                    matches += 2
    print(f"Independent slow policy/branch oracle: {matches} baselines, {total} matched branches", flush=True)


def check_refresh(bin_path, scratch):
    cases = 0
    for B in (2, 3):
        p = scratch / "small-refresh.csv"
        with p.open("w") as stream:
            subprocess.run([bin_path, "1000", str(B)], check=True, stdout=stream)
        rows = [r for k, r in raw(p) if k == "refresh"]
        model = Slow(1000, B, "shield", "label")
        for start in "PS":
            wanted = {r["S_turn"]: r for r in rows if r["starter"] == start}
            live, who, bank, S = set(model.labels), start, 0, 0
            while x := model.pick(live, who):
                if who == "S" and S in wanted:
                    row = wanted.pop(S)
                    original = model.ticket
                    new = model.fresh(live)
                    model.ticket = new
                    y = model.pick(live, who)
                    end = model.complete(live, who, bank)[0]
                    model.ticket = original
                    expected = (row["coupon_move"], row["refreshed_move"], row["refreshed_score"],
                                row["ticketed_faces"], row["new_ticketed_faces"])
                    assert (x, y, end, len(new), len(new.keys() - original.keys())) == expected
                    cases += 1
                live, removed = model.play(live, x, who)
                bank += removed if who == "P" else 0
                S += who == "S"
                who = "P" if who == "S" else "S"
            assert not wanted
    print(f"Independent slow ticket-renewal oracle: {cases} matched branches", flush=True)

    checked_cuts = audited_ablations = 0
    for B in (2, 3):
        for mode in ("periodic", "audit-split", "select"):
            target = scratch / "small-periodic.csv"
            with target.open("w") as stream:
                subprocess.run([bin_path, "1000", f"{mode}{B}"], check=True, stdout=stream)
            rows = list(raw(target))
            for starter in "PS":
                row, = [r for k, r in rows if k in ("periodic", "refresh-path") and r["starter"] == starter]
                checkpoints = iter(r for k, r in rows if k == "refresh-cut" and r["starter"] == starter)
                split_points = iter(r for k, r in rows if k == "refresh-audit-split" and r["starter"] == starter)
                model = Slow(1000, B, "shield", "label")
                live, who = set(model.labels), starter
                baseline = model.complete(live, who, 0)[0]
                next_cut = sum(len(model.us[y] & live) for y in live) // 2
                bank = cuts = added = ply = S = tested = 0
                state = 14695981039346656037
                while x := model.pick(live, who):
                    if who == "S":
                        edges = sum(len(model.us[y] & live) for y in live)
                        if next_cut and edges <= next_cut:
                            while next_cut and edges <= next_cut:
                                next_cut //= 2
                            old = model.ticket
                            new = model.fresh(live)
                            newly = len(new.keys() - old.keys())
                            accepted = True
                            if mode != "periodic":
                                before = model.complete(live, who, bank)[0]
                                model.ticket = new
                                refreshed = model.pick(live, who)
                                after = model.complete(live, who, bank)[0]
                                model.ticket = old
                                accepted = mode == "audit-split" or after < before
                                fields = ("S_turn prefix_plies prefix_hash edges_before live_before ticketed_faces "
                                          "new_ticketed_faces before_move refreshed_move before_forecast "
                                          "refreshed_forecast applied").split()
                                check = next(checkpoints)
                                assert (S, ply, state, edges, len(live), len(new), newly, x, refreshed, before,
                                        after, int(accepted)) == tuple(check[k] for k in fields), (mode, B, starter, check)
                                if mode == "audit-split" and tested < 4:
                                    model.ticket = {t: old.get(t, v) for t, v in new.items()}
                                    support = model.complete(live, who, bank)[0]
                                    model.ticket = {t: v for t, v in new.items() if t in old}
                                    price = model.complete(live, who, bank)[0]
                                    model.ticket = old
                                    check = next(split_points)
                                    keys = ("S_turn prefix_plies prefix_hash new_ticketed_faces before_forecast "
                                            "support_forecast price_forecast refreshed_forecast").split()
                                    assert (S, ply, state, newly, before, support, price,
                                            after) == tuple(check[k] for k in keys)
                                    audited_ablations += 1
                                tested += 1
                            if accepted:
                                added += newly
                                cuts += 1
                                model.ticket = new
                                x = model.pick(live, who)
                    live, removed = model.play(live, x, who)
                    bank += removed if who == "P" else 0
                    state = ((state ^ (x * 2 + (who == "S"))) * 1099511628211) & ((1 << 64) - 1)
                    ply += 1
                    S += who == "S"
                    who = "S" if who == "P" else "P"
                final = bank + (len(live) + (who == "P")) // 2
                assert (cuts, added, baseline, final) == (
                    row["refresh_count"], row["newly_ticketed_total"], row["coupon_score"], row["refreshed_score"],
                )
                assert next(checkpoints, None) is None and next(split_points, None) is None
                if mode == "periodic":
                    assert (ply, bank, len(live)) == (row["interaction_plies"], row["bank_at_tail"], row["isolated_tail"])
                else:
                    assert tested == row["checkpoints"]
                    checked_cuts += tested
    print(f"Independent periodic ticket-renewal oracle: 12 complete matches, {checked_cuts} forecast cuts, "
          f"{audited_ablations} audited ablations", flush=True)

    checks = 0
    for B in (2, 3):
        with target.open("w") as stream:
            subprocess.run([bin_path, "1000", f"split{B}"], check=True, stdout=stream)
        rows = list(raw(target))
        for starter in "PS":
            wanted = {}
            for _, row in rows:
                if row["starter"] == starter:
                    wanted.setdefault(row["S_turn"], []).append(row)
            model = Slow(1000, B, "shield", "label")
            live, who = set(model.labels), starter
            original = model.ticket
            baseline = model.complete(live, who, 0)[0]
            S = bank = 0
            while x := model.pick(live, who):
                if who == "S" and S in wanted:
                    fresh = model.fresh(live)
                    for row in wanted.pop(S):
                        tickets = {
                            "both": fresh,
                            "price": {t: v for t, v in fresh.items() if t in original},
                            "support": {t: original.get(t, v) for t, v in fresh.items()},
                        }[row["method"]]
                        model.ticket = tickets
                        y = model.pick(live, who)
                        result = model.complete(live, who, bank)[0]
                        model.ticket = original
                        assert (x, y, len(tickets), len(tickets.keys() - original.keys()), baseline, result) == (
                            row["coupon_move"], row["refreshed_move"], row["ticketed_faces"], row["new_ticketed_faces"],
                            row["coupon_score"], row["refreshed_score"],
                        )
                        checks += 1
                live, removed = model.play(live, x, who)
                bank += removed if who == "P" else 0
                S += who == "S"
                who = "S" if who == "P" else "P"
            assert not wanted
    print(f"Independent support/price ablation oracle: {checks} matched branches", flush=True)


def check_size(n, cfg):
    p = cfg.raw
    plies, traces = 0, 0
    dirnames = ("", "exhaust", "paired", "adapt", "sensitivity", "beam", "switches")
    for B in (2, 3):
        ar = Arithmetic(n, B)
        for sub in dirnames:
            d = p / sub
            snapshots = {"P": {}, "S": {}}
            if sub == "exhaust" and (d / f"{n}-{B}.csv").exists():
                for kind, r in raw(d / f"{n}-{B}.csv"):
                    if kind == "reply":
                        key = snapshots[r["starter"]].setdefault(r["S_turn"], (set(), r["prefix_hash"]))
                        key[0].add(r["move"])
            for trace in sorted(d.glob(f"N{n}B{B}*")):
                if trace.suffix not in (".base", ".best", ".adapt"):
                    continue
                starter = trace.stem.split(".")[-1]
                s = snapshots[starter] if trace.suffix == ".base" and sub == "exhaust" else None
                c, _, _ = ar.verify(trace, starter, snapshots=s)
                traces += 1
                plies += c
        print(f"N={n} B={B}: arithmetic trace and endpoint checks passed", flush=True)
    return traces, plies


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("raw", type=Path)
    ap.add_argument("--binary", type=Path)
    ap.add_argument("--refresh-binary", type=Path)
    ap.add_argument("--sizes", default="100000,300000,1000000,3000000,10000000")
    ap.add_argument("--jobs", type=int, default=3)
    cfg = ap.parse_args()
    if cfg.binary:
        check_small(str(cfg.binary.resolve()), cfg.raw)
    if cfg.refresh_binary:
        check_refresh(str(cfg.refresh_binary.resolve()), cfg.raw)
    ns = list(map(int, cfg.sizes.split(",")))
    with ProcessPoolExecutor(max_workers=cfg.jobs) as pool:
        results = [j.result() for j in [pool.submit(check_size, n, cfg) for n in ns]]
    print(f"{sum(t for t, _ in results)} completed arithmetic traces, "
          f"{sum(v for _, v in results):,} uncompressed interacting plies", flush=True)


if __name__ == "__main__":
    main()
