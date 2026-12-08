#!/usr/bin/env python3
"""Independently replay every small trace using polynomial long division."""

import csv
import io
import subprocess
import sys


def divmod2(x, d):
    q = 0
    while x.bit_length() >= d.bit_length():
        i = x.bit_length() - d.bit_length()
        q ^= 1 << i
        x ^= d << i
    return q, x


class Reference:
    def __init__(self, m):
        self.top = 1 << m
        self.labels = set(range(2, self.top * 2))
        self.ds, self.us = ({x: set() for x in self.labels} for _ in range(2))
        quotients = {x: {} for x in self.labels}
        for x in self.labels:
            for d in range(2, 1 << (x.bit_length() - 1)):
                q, r = divmod2(x, d)
                if not r:
                    self.ds[x].add(d)
                    self.us[d].add(x)
                    quotients[d][x] = q
        self.irred = {x for x in self.labels if not self.ds[x]}
        self.top_irr = len(self.irred & set(range(self.top, self.top * 2)))
        self.d_order = {x: sorted(self.ds[x]) for x in self.labels}
        self.u_order = {x: sorted(self.us[x], key=quotients[x].__getitem__) for x in self.labels}

    def replay(self, metadata, trace):
        scope, weight, s, starter, tie = metadata
        weight = int(weight)

        def rank(x):
            return x if tie == "label" else x ^ ((1 << (x.bit_length() - 1)) - 1)

        ranks = {x: rank(x) for x in self.labels}
        live = self.labels.copy()
        degree_order = ranks.copy()
        multiple_order = ranks.copy()
        clock = self.top * 2
        first_p = first_s = lower = positive = irr = comp = isolated = 0
        for step, (side, raw_x, raw_left, raw_up, raw_down, raw_score) in enumerate(trace):
            x, left, up, down, score = map(int, (raw_x, raw_left, raw_up, raw_down, raw_score))
            context = (metadata, step, side, x)
            assert side == (starter if step % 2 == 0 else {"S": "P", "P": "S"}[starter]), context
            assert x in live and left == len(live), context
            U = {y: len(self.us[y] & live) for y in live}
            D = {y: len(self.ds[y] & live) for y in live}
            assert (U[x], D[x]) == (up, down), context
            if side == "P":
                candidates = {y for y in live if y >= self.top} if scope.startswith("top") else {
                    y for y in live if not U[y]
                }
                vals = {
                    y: sum((100 if d in self.irred else weight) * U[d] ** 2 for d in self.ds[y] & live)
                    for y in candidates
                }
                best = max(candidates, key=lambda y: (vals[y], ranks[y]), default=None)
                expected_score = vals[best] if best is not None else 0
                if best is None or (not expected_score and scope.endswith("-real")):
                    best = min(
                        (y for y in live if U[y] + D[y]),
                        key=lambda y: (U[y] + D[y], -degree_order[y]),
                        default=max(live, key=ranks.__getitem__),
                    )
                first_p = first_p or x
                lower += x < self.top
                positive += score > 0
                irr += len(self.ds[x] & live & self.irred)
                comp += len((self.ds[x] & live) - self.irred)
            else:
                first_s = first_s or x
                best, expected_score = None, 0
                if s == "prime":
                    best = min((self.irred & live) or live, key=ranks.__getitem__)
                elif s == "divkill":
                    best = max(live, key=lambda y: (U[y], multiple_order[y]))
                    expected_score = U[best]
                else:
                    if s == "topkill":
                        targets = {y: 1 for y in live if y >= self.top}
                    else:
                        targets = {y: (65536 + (1 + D[y]) // 2) // (1 + D[y]) for y in live if not U[y]}
                    vals = {y: sum(targets.get(t, 0) for t in self.us[y] & live) for y in live}
                    best = max(live, key=lambda y: (vals[y], -ranks[y]))
                    expected_score = vals[best]
                if s != "prime" and not expected_score:
                    best = max(live, key=lambda y: (U[y] + D[y], degree_order[y]))
            assert (x, score) == (best, expected_score), (context, score, best, expected_score)
            isolated += not up and not down
            removed = [x] + [y for y in self.d_order[x] if y in live] + [
                y for y in self.u_order[x] if y in live
            ]
            live.difference_update(removed)
            for y in removed:
                for d in self.d_order[y]:
                    if d in live:
                        clock += 1
                        degree_order[d] = multiple_order[d] = clock
                for t in self.u_order[y]:
                    if t in live:
                        clock += 1
                        degree_order[t] = clock
        assert not live, (metadata, len(live))
        return (len(trace), first_p, first_s, lower, positive, irr, comp, isolated, self.top_irr)


def verify(binary, high):
    ntraces = nplies = 0
    for m in range(1, high + 1):
        reference = Reference(m)
        game = subprocess.run(
            [binary, str(m), "top,max,top-real,max-real", "1,.25,.1,.03,0",
             "topkill,divkill,prime,anti", "both", "both", "trace"],
            check=True, capture_output=True, text=True,
        )
        parsed = iter(csv.reader(io.StringIO(game.stderr)))
        rows = list(csv.DictReader(io.StringIO(game.stdout)))
        assert len(rows) == 320, (m, len(rows))
        for row in rows:
            assert int(row["N"]) == len(reference.labels) and int(row["M"]) == m
            keys = ("P_scope", "composite_pct", "S", "starter", "tie")
            meta = tuple(row[key] for key in keys)
            assert next(parsed) == ["match", str(m), *meta]
            trace = [next(parsed) for _ in range(int(row["plies"]))]
            sums = reference.replay(meta, trace)
            cols = (
                "plies", "first_P", "first_S", "P_lower", "P_positive", "P_live_irr_blocked",
                "P_live_comp_blocked", "isolated_plays", "top_irr",
            )
            assert sums == tuple(int(row[col]) for col in cols), (row, sums)
            ntraces += 1
            nplies += len(trace)
        assert next(parsed, None) is None
        print(f"M={m}: {len(rows)} traces verified", flush=True)
    print(f"{ntraces} complete traces and {nplies} plies verified")


if __name__ == "__main__":
    verify(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8)
