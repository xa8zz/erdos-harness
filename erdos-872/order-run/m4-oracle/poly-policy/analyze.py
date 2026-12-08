#!/usr/bin/env python3
"""Collate complete grids, summarize restricted envelopes, and fit local slopes."""

import argparse
import csv
from itertools import product
from math import log
from pathlib import Path
import re
from statistics import mean


SCOPES = ("top", "max", "top-real", "max-real")
COMPOSITE_PCTS = ("100", "25", "10", "3", "0")
S_POLICIES = ("topkill", "divkill", "prime", "anti")
STARTERS = ("P", "S")
TIES = ("label", "reverse")
MATCH_KEYS = ("P_scope", "composite_pct", "S", "starter", "tie")


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def emit(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def irreducibles(m):
    counts = {}
    for k in range(1, m + 1):
        proper = sum(d * counts[d] for d in range(1, k) if k % d == 0)
        counts[k], remainder = divmod((1 << k) - proper, k)
        if remainder:
            raise AssertionError((k, proper))
    return counts[m]


def validate(m, n, row):
    vals = {key: int(row[key]) for key in (
        "plies", "first_P", "first_S", "P_lower", "P_positive", "P_live_irr_blocked",
        "P_live_comp_blocked", "isolated_plays", "top_irr",
    )}
    plies, floor = vals["plies"], vals["top_irr"]
    p_turns = (plies + (row["starter"] == "P")) // 2
    x, y = vals["first_P"], vals["first_S"]
    ok = (
        int(row["M"]) == m and int(row["N"]) == n and floor == irreducibles(m)
        and floor <= vals["isolated_plays"] <= plies <= n
        and 0 <= vals["P_lower"] <= p_turns and 0 <= vals["P_positive"] <= p_turns
        and 0 <= vals["P_live_irr_blocked"] + vals["P_live_comp_blocked"] <= n - plies
        and 2 <= x <= n + 1 and 2 <= y <= n + 1
        and (m < 2 or row["starter"] == "S" or (x >= 1 << m and x & 1 == 0 and x.bit_count() % 2 == 0))
        and (row["starter"] == "P" or row["S"] == "anti" or y in (2, 3))
    )
    if not ok:
        raise ValueError(f"M={m}: inconsistent row: {row}")


def collect(raw):
    expected = set(product(SCOPES, COMPOSITE_PCTS, S_POLICIES, STARTERS, TIES))
    data = {}
    for path in raw.iterdir():
        match = re.fullmatch(r"M(\d+)\.csv", path.name)
        if not match:
            continue
        m = int(match[1])
        rows = read(path)
        keys = {tuple(row[key] for key in MATCH_KEYS) for row in rows}
        if keys != expected or len(rows) != len(expected):
            raise ValueError(f"{path}: expected all {len(expected)} distinct cells, saw {len(rows)}")
        for row in rows:
            validate(m, (2 << m) - 2, row)
        data[m] = rows
    if not data or set(data) != set(range(min(data), max(data) + 1)):
        raise ValueError(f"{raw}: missing degrees in requested range")
    return dict(sorted(data.items()))


def local_slope(xs, ys):
    xbar, ybar = mean(xs), mean(ys)
    return sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys)) / sum((x - xbar) ** 2 for x in xs)


def slope_cols(window, coord):
    return -local_slope([coord(n) for _, n, _, _ in window], [log(t / n) for _, n, t, _ in window])


def f(x):
    return f"{x:.8f}"


def fits(points, **meta):
    def log_base(n):
        return log(log(n))

    def loglog_base(n):
        return log(log(log(n)))

    for i, (m, n, t, floor) in enumerate(points):
        row = dict(
            **meta, M=m, N=n, plies=t, fraction=f(t / n), rho=f(t / n * log(n)),
            top_irr=floor, plies_over_top_irr=f(t / floor) if floor else "",
            alpha_prev=f(slope_cols(points[i-1:i+1], log_base)) if i else "",
            alpha_prev2=f(slope_cols([points[i-2], points[i]], log_base)) if i >= 2 else "",
            N_fit5_start=points[i-4][1] if i >= 4 else "",
            alpha_fit5=f(slope_cols(points[i-4:i+1], log_base)) if i >= 4 else "",
            gamma_fit5=f(slope_cols(points[i-4:i+1], loglog_base)) if i >= 4 else "",
        )
        yield row


def matrix(data):
    rows = []
    for m, matches in data.items():
        values = {
            tuple(row[key] for key in MATCH_KEYS): int(row["plies"]) for row in matches
        }
        for starter, tie in product(STARTERS, TIES):
            p_options = list(product(SCOPES, COMPOSITE_PCTS))
            row_min = {
                (p, w): min(values[p, w, s, starter, tie] for s in S_POLICIES)
                for p, w in p_options
            }
            col_max = {s: max(values[p, w, s, starter, tie] for p, w in p_options) for s in S_POLICIES}
            maximin, minimax = max(row_min.values()), min(col_max.values())
            rows.append(dict(
                M=m, N=matches[0]["N"], starter=starter, tie=tie,
                row_maximin=maximin, col_minimax=minimax,
                maximin_P=";".join(f"{p}:{w}" for (p, w), val in row_min.items() if val == maximin),
                minimax_S=";".join(s for s, val in col_max.items() if val == minimax),
            ))
    return rows


def analyze(data, envelope, integer):
    series = {}
    top_irr = {}
    for m, rows in data.items():
        for row in rows:
            key = tuple(row[key] for key in MATCH_KEYS)
            top_irr[m] = int(row["top_irr"])
            series.setdefault(key, []).append((m, int(row["N"]), int(row["plies"]), top_irr[m]))
    for key, points in series.items():
        yield from fits(points, board="F2[t]", series="fixed", **dict(zip(MATCH_KEYS, key)))
    for starter, tie in product(STARTERS, TIES):
        for what in ("row_maximin", "col_minimax"):
            points = [
                (r["M"], int(r["N"]), r[what], top_irr[r["M"]])
                for r in envelope if (r["starter"], r["tie"]) == (starter, tie)
            ]
            yield from fits(points, board="F2[t]", series=what, P_scope="", composite_pct="",
                            S="", starter=starter, tie=tie)
    for s in ("topkill", "divkill", "prime"):
        points = sorted(
            (("", int(row["n"]) - 1, int(row["length"]), "") for row in integer
             if row["P"] == "burnsq" and row["S"] == s),
            key=lambda point: point[1],
        )
        if points:
            yield from fits(points, board="integers", series="fixed", P_scope="top-burnsq",
                            composite_pct="100", S=s, starter="P", tie="historical")


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("raw", type=Path, help="directory of complete M<number>.csv files")
    arg.add_argument("out", type=Path, help="output directory")
    arg.add_argument("--integer", type=Path, default=Path(__file__).resolve().parents[2] /
                     "a3-empirical" / "robustness.csv", help="historical integer benchmark")
    opts = arg.parse_args()
    opts.out.mkdir(parents=True, exist_ok=True)
    data = collect(opts.raw)
    envelope = matrix(data)
    emit(opts.out / "matches.csv", [row for rows in data.values() for row in rows])
    emit(opts.out / "matrix.csv", envelope)
    emit(opts.out / "fits.csv", list(analyze(data, envelope, read(opts.integer))))


if __name__ == "__main__":
    main()
