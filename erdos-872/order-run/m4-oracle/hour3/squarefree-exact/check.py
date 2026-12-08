"""Audit geometry by subset enumeration; solve small cases by direct minimax."""

import argparse
import csv
import io
import subprocess
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, isqrt
from pathlib import Path

from plan import primary_b


def faces(n, b):
    prime = bytearray(b"\1") * (n + 1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes((n - p * p) // p + 1)
    generators = [p for p in range(max(2, b + 1), n + 1) if prime[p]]
    out = {}

    def visit(start, prefix, value):
        for i in range(start, len(generators)):
            p = generators[i]
            x = value * p
            if x > n:
                break
            support = (*prefix, p)
            out[x] = support
            visit(i + 1, support, x)

    visit(0, (), 1)
    return out, generators


def partition(board):
    used = {p for support in board.values() if len(support) > 1 for p in support}
    return (
        sorted(x for x, support in board.items() if len(support) > 1 or x in used),
        sorted(x for x, support in board.items() if len(support) == 1 and x not in used),
    )


def geometry(board, live, isolates, n):
    core = {x for x in live if board[x][-1] ** 2 <= n}
    fibers = Counter(board[x][-1] for x in live if x not in core)
    ranks = Counter(map(len, board.values()))
    overlap = Counter(pair for support in board.values() if len(support) == 3
                      for pair in combinations(support, 2))
    return {
        "vertices": len(board), "interacting": len(live), "isolates": len(isolates),
        "core": len(core), "core_primes": sum(len(board[x]) == 1 for x in core),
        "fibers": len(fibers), "max_fiber": max(fibers.values(), default=0),
        "faces2": ranks[2], "faces3": ranks[3],
        "faces4plus": sum(v for k, v in ranks.items() if k >= 4),
        "pairs3_share_face": sum(comb(v, 2) for v in overlap.values()),
        "max_rank": max(ranks, default=0),
    }


def raw(live, isolates, primes, verify_reply=True, prime_only=False):
    up = [sum(1 << i for i, y in enumerate(live) if y % x == 0) for x in live]
    down = [sum(1 << i for i, y in enumerate(live) if x % y == 0) for x in live]
    prime_set = set(primes)
    atom = {q: i for i, q in enumerate(live) if q in prime_set}

    @cache
    def score(m, r):
        if not m:
            return (r + 1) // 2, r // 2
        p, s = (-1, len(live) + r + 1)
        if r:
            x, y = score(m, r - 1)
            p, s = y + 1, x
        need_atom = prime_only and any(m & (1 << i) and up[i] & m != 1 << i for i in atom.values())
        for i in range(len(live)):
            bit = 1 << i
            if not bit & m:
                continue
            if up[i] & m == bit:
                p = max(p, (down[i] & m).bit_count() + score(m & ~down[i], r)[1])
            if down[i] & m == bit and (not need_atom or live[i] in prime_set or up[i] & m == bit):
                s = min(s, score(m & ~up[i], r)[0])
        return p, s

    m = (1 << len(live)) - 1
    r = len(isolates)
    p, s = score(m, r)
    ps = {x for i, x in enumerate(live) if up[i] == 1 << i
          and down[i].bit_count() + score(m & ~down[i], r)[1] == p}
    ss = {x for i, x in enumerate(live) if down[i] == 1 << i
          and score(m & ~up[i], r)[0] == s}
    if r:
        p_tail, s_tail = score(m, r - 1)
        if 1 + s_tail == p:
            ps.update(isolates)
        if p_tail == s:
            ss.update(isolates)
    if verify_reply:
        options = [(m & ~down[i], isolates) for i in range(len(live)) if up[i] == 1 << i]
        if isolates:
            options.append((m, isolates[1:]))
        for child, external in options:
            remaining = set(external) | {q for q, i in atom.items() if child & (1 << i)}
            if not remaining:
                assert not child
                continue
            first = min(remaining)
            post = (child & ~up[atom[first]], len(external)) if first in atom else (child, len(external) - 1)
            assert score(*post)[0] == score(child, len(external))[1]
    return p, s, ps, ss, score.cache_info().currsize


def openers(row, board, primes, n):
    if not board:
        assert not any(row[k] for k in ("opener_P", "opener_S", "primorial_optimal", "least_optimal"))
        return None
    p, s = int(row["opener_P"]), int(row["opener_S"])
    assert len(board[s]) == 1 and p in board
    assert p * next((q for q in primes if q not in board[p]), n + 1) > n
    smallest_p, primorial = primes[0], 1
    for q in primes:
        if primorial * q > n:
            break
        primorial *= q
    assert (p == primorial) == bool(int(row["primorial_optimal"]))
    assert (s == smallest_p) == bool(int(row["least_optimal"]))
    return p, s, primorial, smallest_p


def eval_row(row, audit_raw, prime_only=False):
    n, b = int(row["n"]), int(row["B"])
    board, primes = faces(n, b)
    live, isolates = partition(board)
    geom = geometry(board, live, isolates, n)
    assert all(int(row[k]) == v for k, v in geom.items()), (n, b, row, geom)
    pair = int(row["E_P"]), int(row["E_S"])
    assert all(0 <= v <= len(board) for v in pair), (n, b, pair)
    assert prime_only or pair[1] <= pair[0], (n, b, pair)
    opts = openers(row, board, primes, n)
    if not audit_raw:
        return 0
    p, s, ps, ss, states = raw(live, isolates, primes, not prime_only, prime_only)
    assert (p, s) == pair, (n, b, p, s, pair)
    if opts:
        op, os, primorial, least = opts
        assert op in ps and os in ss, (n, b, op, os, ps, ss)
        assert (primorial in ps) == bool(int(row["primorial_optimal"]))
        assert (least in ss) == bool(int(row["least_optimal"]))
    return states


def composite_counterexample():
    board, primes = faces(35, 0)
    live = set(board)
    for move, x in enumerate((19, 23, 29, 31, 33, 13, 35, 21, 14)):
        assert x in live
        if move % 2:
            assert all(y == x or x % y for y in live)
            live = {y for y in live if y % x}
        else:
            assert all(y == x or y % x for y in live)
            live = {y for y in live if x % y}
    assert live == {6, 10, 15, 17, 22, 30, 34}
    _, s, _, options, _ = raw(sorted(live), [], primes, False)
    assert (s, options) == (3, {6, 10, 15})
    assert raw(sorted(v for v in live if v % 17), [], primes, False)[0] == 4


def main():
    p = argparse.ArgumentParser()
    p.add_argument("binary")
    p.add_argument("--tt-log", default="14")
    p.add_argument("--csv-file", type=Path)
    p.add_argument("--m1-binary")
    p.add_argument("--prime-only", action="store_true")
    args = p.parse_args()
    assert [(n, primary_b(n)) for n in (2, 3, 15, 16, 1618, 1619)] == [
        (2, -1), (3, 0), (15, 0), (16, 1), (1618, 1), (1619, 2)
    ]
    composite_counterexample()
    small = [(n, b) for n in range(2, 37) for b in (0, 2, 3, 5, 7, 11)]
    small += [(n, b) for n, b in [
        (2, -1), (16, 1), (75, 3), (120, 2), (155, 5), (250, 7), (350, 11), (1100, 17), (1040, 23),
    ] if len(partition(faces(n, b)[0])[0]) <= 24]
    parse = subprocess.run([args.binary, args.tt_log], input="".join(f"{n} {b}\n" for n, b in small),
                           check=True, capture_output=True, text=True)
    rows = list(csv.DictReader(io.StringIO(parse.stdout)))
    assert [(int(r["n"]), int(r["B"])) for r in rows] == small
    states = sum(eval_row(row, True, args.prime_only) for row in rows)
    print(f"raw: {len(rows)} boards, {states} memo states, both starters and opener tests")
    if args.m1_binary:
        assert not args.prime_only
        old = subprocess.run([args.m1_binary, "78"], check=True, capture_output=True, text=True).stdout
        row = old.strip().splitlines()[-1].split()
        new = subprocess.run([args.binary, args.tt_log], input="78 0\n",
                             check=True, capture_output=True, text=True).stdout
        val = next(csv.DictReader(io.StringIO(new)))
        assert row[:5] == ["78", "24", "15", "30", "0"] and row[-1] == "78;"
        assert [int(val[k]) for k in ("E_P", "E_S", "opener_P", "primorial_optimal")] == [24, 15, 78, 0]
        print("M1 precedent: n=78, B=0, scores (24,15); unique P opener 78")
    if args.csv_file:
        with args.csv_file.open() as f:
            data = list(csv.DictReader(f))
        unique = set()
        for row in data:
            n, b = int(row["n"]), int(row["B"])
            assert (n, b) not in unique and row["status"] == "exact"
            unique.add((n, b))
            eval_row(row, False, args.prime_only)
        print(f"CSV: {len(data)} unique boards checked by independent prime-subset enumeration")


if __name__ == "__main__":
    main()
