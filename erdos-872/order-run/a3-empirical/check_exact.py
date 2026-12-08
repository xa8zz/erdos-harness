"""Check the executable against unpruned game recursion and the corrected old files."""

import argparse
import csv
import functools
import io
import itertools
import pathlib
import random
import subprocess


HERE = pathlib.Path(__file__).resolve().parent
PROBLEM = HERE.parent.parent


def reference(closed):
    @functools.cache
    def rec(mask, passes, short):
        if not mask:
            return passes
        vals = [rec(mask & ~c, passes, not short)
                for i, c in enumerate(closed) if mask >> i & 1]
        if passes:
            vals.append(rec(mask, passes - 1, not short))
        return 1 + (min if short else max)(vals)
    return rec


def brute_board(n):
    board = range(2, n + 1)
    closed = [sum(1 << j for j, y in enumerate(board) if x % y == 0 or y % x == 0)
              for x in board]
    f = reference(closed)
    return tuple(f((1 << len(board)) - 1, 0, s) for s in [False, True])


def passes():
    rng = random.Random(872)
    samples = 0
    for n in range(1, 10):
        edges = list(itertools.combinations(range(n), 2))
        graphs = (range(1 << len(edges)) if n <= 5 else
                  [rng.getrandbits(len(edges)) for _ in range(400)])
        for edgeset in graphs:
            closed = [1 << i for i in range(n)]
            for j, (u, v) in enumerate(edges):
                if edgeset >> j & 1:
                    closed[u] |= 1 << v
                    closed[v] |= 1 << u
            f = reference(closed)
            for s in [False, True]:
                for t in range(3):
                    all_live = (1 << n) - 1
                    assert f(all_live, t + 2, s) == 2 + f(all_live, t, s)
            samples += 1
    return samples


def run(binary, nmax, brute):
    raw = subprocess.check_output([binary, "2", str(nmax), "19"], text=True)
    data = {int(r["n"]): (int(r["L_P"]), int(r["L_S"])) for r in csv.DictReader(io.StringIO(raw))}
    for n in range(2, brute + 1):
        ref = brute_board(n)
        assert data[n] == ref, (n, data[n], ref)
    seen = set()
    for path in ["exact_corrected.csv", "run_59_65.csv", "run128_66up.csv"]:
        for row in csv.DictReader((PROBLEM / "fable" / path).open()):
            n = int(row["n"])
            if n in data:
                assert data[n][0] == int(row["L"]), (n, row, data[n])
                seen.add(n)
    poisoned = [(int(r["n"]), int(r["L_n"]), data[int(r["n"])][0])
                for r in csv.DictReader((PROBLEM / "phase1/exact_minimax.csv").open())
                if int(r["n"]) in data and int(r["L_n"]) != data[int(r["n"])][0]]
    print(f"both turns agree with unpruned recursion n=2..{brute}")
    print(f"P matches Fable at {len(seen)} integers, n=2..{max(seen)}")
    print("phase1 disagreements (n, old, corrected):", poisoned)
    print(f"neutral-pair identity checked on {passes()} graphs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--nmax", type=int, default=80)
    parser.add_argument("--brute", type=int, default=32)
    args = parser.parse_args()
    run(args.binary, args.nmax, args.brute)
