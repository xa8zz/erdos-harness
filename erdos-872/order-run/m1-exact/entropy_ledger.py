"""Exact disintegration of a terminal antichain's log-density, not an exponent fit."""

import argparse
import csv
from collections import Counter, defaultdict
from math import isqrt, log
from pathlib import Path


def decompose(n, bins):
    spf = list(range(n + 1))
    for p in range(2, isqrt(n) + 1):
        if spf[p] == p:
            for x in range(p * p, n + 1, p):
                if spf[x] == x:
                    spf[x] = p
    low, high = log(log(2)), log(log(n))
    for x in range(2, n + 1):
        blocks = [[] for _ in range(bins)]
        while x > 1:
            p = spf[x]
            e = 0
            while x % p == 0:
                e += 1
                x //= p
            j = min(bins - 1, int(bins * (log(log(p)) - low) / (high - low)))
            blocks[j].append((p, e))
        yield tuple(tuple(row) for row in blocks)


def divergences(n, selected, bins=4, reverse=False):
    selected = set(selected)
    size = len(selected)
    total = log((n - 1) / size)
    want = [Counter() for _ in range(bins)]
    base = [Counter() for _ in range(bins)]
    for x, rows in enumerate(decompose(n, bins), 2):
        sig = tuple(tuple(sorted(e for _, e in row)) for row in rows)
        if reverse:
            rows = rows[::-1]
        for i in range(bins):
            key = (sig, rows[:i])
            base[i][key] += 1
            if x in selected:
                want[i][key] += 1
    path = [0.0] + [
        total + sum(a / size * log(a / c[x]) for x, a in b.items())
        for b, c in zip(want, base)
    ] + [total]
    increments = [b - a for a, b in zip(path, path[1:])]
    assert min(increments) > -1e-11 and abs(sum(increments) - total) < 1e-10
    return total, increments


def games(trace):
    if trace:
        n, filename = trace
        rows = Path(filename).read_text().splitlines()
        moves = [int(s.split()[1]) for s in rows if s.startswith(("P ", "S "))]
        assert len(moves) == len(set(moves))
        yield int(n), "trace", moves
        return
    lines = Path(__file__).parents[1] / "a3-empirical" / "optimal_lines.csv"
    groups = defaultdict(list)
    for row in csv.DictReader(lines.open()):
        groups[int(row["n"]), row["starter"]].append(int(row["chosen"]))
    for (n, who), moves in groups.items():
        yield n, who, moves


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--trace", nargs=2, metavar=("N", "PATH"))
    p.add_argument("--bins", type=int, default=4)
    args = p.parse_args()
    print("n,source,size,order,total,pooled_profile," + ",".join(f"reveal_{i+1}" for i in range(args.bins)))
    for n, who, chosen in games(args.trace):
        for reverse in [False, True]:
            d, increments = divergences(n, chosen, args.bins, reverse)
            print(f"{n},{who},{len(chosen)},{'high' if reverse else 'low'}," +
                  ",".join(f"{v:.9f}" for v in [d, *increments]))


if __name__ == "__main__":
    main()
