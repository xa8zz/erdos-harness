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


def draft():
    rng = random.Random(872)
    for _ in range(1000):
        components = tuple(tuple(rng.randint(1, 3) for _ in range(rng.randint(2, 3)))
                           for _ in range(rng.randint(0, 4)))
        p = rng.randint(0, 3)

        @functools.cache
        def rec(comps, t, short):
            if not comps:
                return t
            choices = [1 + rec(comps[:j]+comps[j+1:], t+a-1, not short)
                       for j, sizes in enumerate(comps) for a in sizes]
            if t:
                choices.append(1 + rec(comps, t-1, not short))
            return (min if short else max)(choices)

        spreads = sorted((max(c)-min(c) for c in components), reverse=True)
        for s in (False, True):
            assert rec(components,p,s) == p + sum(map(min,components)) + sum(spreads[int(s)::2])


def witnesses():
    for n, moves, expected in [(9,[9,5],(3,3,2)),(75,[69,4,73,9,66,7],(22,21,18))]:
        live = set(range(2,n+1))
        for x in moves:
            assert x in live
            live = {y for y in live if y % x and x % y}
        core = [x for x in live if any(y != x and (y % x == 0 or x % y == 0) for y in live)]
        t = len(live) - len(core)
        d = [sum(1<<j for j,y in enumerate(core) if y%x == 0 or x%y == 0) for x in core]
        f, m, s = reference(d), (1<<len(d))-1, bool(len(moves)%2)
        vals = f(m,t,s), t+f(m,0,s), t+f(m,0,bool(s^(t%2)))
        assert vals == expected, (n, vals, expected)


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
    draft()
    witnesses()
    print("2000 pure draft values and both reachable isolate witnesses checked independently")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    parser.add_argument("--nmax", type=int, default=80)
    parser.add_argument("--brute", type=int, default=32)
    args = parser.parse_args()
    run(args.binary, args.nmax, args.brute)
