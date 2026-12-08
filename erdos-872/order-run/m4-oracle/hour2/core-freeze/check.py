import csv
import itertools
import math
import subprocess
import sys
from fractions import Fraction

from collect import FIBER, MATCH


def reference(n, cutoff, p_first, raw_p, raw_s, force):
    vertices = set(range(2, n+1))
    proper_divisors = {x: {d for d in range(2, x) if x % d == 0} for x in vertices}
    proper_multiples = {x: set(range(2*x, n+1, x)) for x in vertices}
    primes = sorted(x for x in vertices if not proper_divisors[x])
    omega = {}
    for x in sorted(vertices):
        omega[x] = 1 + omega.get(x // min(proper_divisors[x], default=x), 0)
    tail_floor = math.floor(n / math.log(n)**2)
    tail = {x for x in vertices if x > tail_floor}
    live = vertices.copy()
    D, U = set(), set()
    core = set(range(2, cutoff+1))
    root_fibers = [p for p in primes if cutoff and p * cutoff > n]
    trace = []
    p = p_first
    snapshot = None

    def save():
        phase_D = D & core
        groups = {}
        for q in range(1, cutoff):
            factor_set = {1} | {k for k in phase_D if k <= q}
            roots = {r for r in root_fibers if n // r == q}
            keep = roots & live
            fiber_live = {r*k for r in keep for k in factor_set}
            for r in keep:
                expected = {r*k for k in factor_set}
                assert expected == live & ({r} | proper_multiples[r])
                assert all(
                    not live & (proper_multiples[x] | proper_divisors[x]) - expected
                    for x in expected
                )
            groups[q] = (factor_set, keep, roots & D, roots & U, fiber_live)
        return phase_D, len(trace), "PS"[not p] if live else "-", len(D & tail), len(live), groups

    if not core:
        snapshot = save()
    core_P = core_S = core_choices = gate_checks = gate_disagreements = first_disagreement = 0
    while live:
        downs = {x: proper_divisors[x] & live for x in live}
        ups = {x: proper_multiples[x] & live for x in live}
        if p:
            def pk(x):
                if raw_p:
                    score = sum(Fraction(len(ups[d])**3, 4**(omega[d]-1))
                                for d in downs[x]) / (n // x)
                else:
                    score = 64 * len(({x} | downs[x]) & tail)
                    score += sum(math.floor(16 * math.log2(1 + len(ups[d] & tail)) + .5)
                                 // 2**(omega[d]-1) for d in downs[x])
                return score, x

            x = max((x for x in live if not ups[x]), key=pk)
            erased = {x} | downs[x]
            D |= erased
            core_P += bool(erased & core)
        else:
            def sk(x):
                if raw_s:
                    score = sum(
                        math.floor(Fraction(3 * 65536, len(ups[y]) + len(downs[y]) + 2) + Fraction(1,2))
                        for y in ups[x]
                    ) * (3 if x in primes else 2)
                    return score, -x
                score = sum(
                    math.floor(Fraction(65536, len(downs[y]) + 1) + Fraction(1,2))
                    for y in ({x} | ups[x]) & tail
                )
                return score, len(ups[x]), -x

            x = max((x for x in live if not downs[x]), key=sk)
            if live & core:
                gate_checks += 1
                forced_x = max((x for x in live & core if not downs[x]), key=sk)
                if forced_x != x:
                    gate_disagreements += 1
                    first_disagreement = first_disagreement or len(trace)+1
                if force:
                    x = forced_x
            erased = {x} | ups[x]
            U |= erased
            core_S += bool(erased & core)
            core_choices += x in core
        live -= erased
        assert not D & U and len(D | U | live) == n-1
        assert all(proper_divisors[d] <= D for d in D)
        assert all(proper_multiples[u] <= U for u in U)
        trace.append(["T", str(len(trace)+1), "P" if p else "S", str(x), *map(str, sorted(erased))])
        p = not p
        if snapshot is None and not live & core:
            snapshot = save()

    phase_D, clear_ply, next_mover, clear_v, live_at_clear, groups = snapshot
    core_mask = format(sum(1 << (k-2) for k in phase_D), "x")
    counts = [0] * 5
    out_fibers = []
    common = [n, cutoff, "P" if p_first else "S", "raw" if raw_p else "tail",
              "raw" if raw_s else "tail", "force" if force else "control"]
    for q, (factors, kept, to_D, to_U, fiber_live) in groups.items():
        mask = format(sum(1 << (k-1) for k in factors), "x")
        values = [len(kept), len(to_D), len(to_U), len(fiber_live), len(D & tail & fiber_live)]
        counts = [a+b for a,b in zip(counts, values)]
        row = ["F", *common, q, core_mask, mask, *values]
        assert len(row) == len(FIBER.split(",")) + 1
        out_fibers.append(list(map(str,row)))

    v = len(D & tail)
    first_P = next((row[3] for row in trace if row[2] == "P"), 0)
    first_S = next((row[3] for row in trace if row[2] == "S"), 0)
    row = ["M", *common, tail_floor, v, len(trace), first_P, first_S, clear_ply, next_mover,
           live_at_clear, clear_v, core_mask, len(phase_D), len(core - phase_D), core_P, core_S,
           core_choices, gate_checks, gate_disagreements, first_disagreement,
           *counts, v-counts[-1], v-counts[-1]-clear_v]
    assert len(row) == len(MATCH.split(",")) + 1
    return trace + [list(map(str,row))] + out_fibers


if __name__ == "__main__":
    binary = sys.argv[1]
    cases = [(n, y) for n in (9, 17, 23, 37, 63, 97, 130, 192, 257, 386)
             for y in sorted({0, 1, 2, math.isqrt(n), math.isqrt(n)//2})]
    count = moves = 0
    for n, y in cases:
        for starter, p, s in itertools.product("PS", ("raw","tail"), ("raw","tail")):
            args = [binary, str(n), str(y), starter, p, s, "both", "trace"]
            actual = subprocess.run(args, check=True, stdout=subprocess.PIPE,
                                    stderr=subprocess.DEVNULL, text=True).stdout
            actual = list(csv.reader(actual.splitlines()))
            expect = reference(n, y, starter == "P", p == "raw", s == "raw", False)
            expect += reference(n, y, starter == "P", p == "raw", s == "raw", True)
            assert actual == expect, (args, next(itertools.dropwhile(
                lambda v: v[0] == v[1], itertools.zip_longest(actual,expect)), None))
            count += 2
            moves += sum(row[0] == "T" for row in expect)
    print(f"{count} independently replayed matches; {moves} moves, all selected endpoints,"
          " removed sets, snapshot masks, fiber disconnections, and scores agree")
