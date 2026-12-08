"""Replay Wave 1's actual moves. Attribute targets and measure legal carrier loss."""

import argparse
import csv
from array import array
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from subprocess import PIPE, run

from component_bank import bank, component_boxes


class Board:
    def __init__(self, n):
        self.n = n
        self.spf = array("i", range(n+1))
        for p in range(2, isqrt(n)+1):
            if self.spf[p] == p:
                for x in range(p*p, n+1, p):
                    if self.spf[x] == x:
                        self.spf[x] = p
        self.owner = array("i", [0])*(n+1)
        self.rank = bytearray(n+1)
        for d in range(2, n+1):
            self.rank[d] = 1+self.rank[d//self.spf[d]]
            if not self.owner[d] and d*self.spf[d] > n:
                for v in range(d, n+1, d):
                    assert not self.owner[v]
                    self.owner[v] = d

    def divisors(self, v):
        ds = [1]
        while v != 1:
            p = self.spf[v]
            old = ds.copy()
            power = p
            while v%p == 0:
                v //= p
                ds.extend(y*power for y in old)
                power *= p
        return ds

    def label(self, x):
        return ["uncovered", "prime", "semiprime", "3+"][min(3, self.rank[self.owner[x]])]


def probe_packs(b, live):
    n = b.n
    result = Counter()
    witness = None
    for p in range(isqrt(n)+1, n//12+1):
        if p != b.spf[p]:
            continue
        Q = n//p
        if live[p] or Q < 12:
            continue
        for a, z in [(2, 4), (5, 12), (13, 30)]:
            opts = [q for q in range(a, min(z, Q//2)+1) if b.spf[q] == q and live[p*q]]
            if len(opts) < 2:
                continue
            weights = Counter()
            for j in range((n//2)//p+1, Q+1):
                if live[p*j]:
                    ds = [q for q in opts if j != q and j%q == 0]
                    if len(ds) == 1:
                        weights[ds[0]] += 1
            qs = sorted(weights)
            size, cap = 1, 0
            for q in qs:
                if size*q <= Q:
                    size *= q
                    cap += 1
                else:
                    break
            if cap < 2:
                continue
            mass = sum(weights.values())
            ys = [j for j in range(2, Q+1) if live[p*j]]
            actual = max((sum(j != q and j%q == 0 for q in qs) for j in ys), default=0)
            assert 1 <= actual <= cap
            result["pack_stars"] += 1
            result["pack_slot_incidences"] += mass
            if actual < cap:
                result["lowered_stars"] += 1
                result["lowered_slot_incidences"] += mass
                if witness is None:
                    witness = (p, Q, a, z, qs, cap, actual)
                if actual == 1:
                    result["no_double_stars"] += 1
                    result["no_double_slot_incidences"] += mass
            legal_c = component_boxes(qs, ys, weights)
            arith_c = component_boxes(qs, range(2, Q+1), weights)
            if len(legal_c) > len(arith_c):
                result["fragmented_stars"] += 1
                result["fragmented_targets"] += mass
            for c in legal_c:
                ref = F()
                for q in c:
                    k, volume = 1, q
                    for s in qs:
                        if q != s and volume*s <= Q:
                            volume *= s
                            k += 1
                    ref += F(k, 1+k)*weights[q]
                box = bank([[weights[q] for q in c]])
                result["component_credit"] += max(F(), ref-box)
            result["total_reference"] += sum(weights.values())
    return result, witness


def replay(b, moves, probe):
    n = b.n
    live = bytearray([1])*(n+1)
    live[0:2] = bytes(2)
    scores, kills, packs, examples = Counter(), Counter(), [], []
    for ix, (seat, x) in enumerate(moves):
        assert live[x] and seat == "PS"[ix%2]
        scores[seat, b.label(x), "upper" if 2*x > n else "lower"] += 1
        ds = b.divisors(x)
        if seat == "S":
            struck = {y for y in range(x*2, n+1, x) if live[y] and 2*y > n}
            nr = len({b.owner[y] for y in struck if b.owner[y]})
            origin = ("inside" if b.owner[x] else
                      ("outside-prime" if b.spf[x] == x else "outside-composite"))
            if b.owner[x]:
                assert all(b.owner[y] == b.owner[x] for y in struck)
            for y in struck:
                kills[origin, x*x>n, b.label(y), nr >= 2] += 1
            if x*x > n and nr >= 2 and origin == "outside-composite" and len(examples) < 5:
                examples.append((ix+1, x, len(struck), nr, min(struck), max(struck)))
        for d in ds:
            live[d] = 0
        for y in range(x, n+1, x):
            live[y] = 0
        if probe and ix+1 in {20, 200, 2000, 20000}:
            measure, witness = probe_packs(b, live)
            packs.append((ix+1, measure, witness))
    assert not any(live)
    return scores, kills, packs, examples


def write(path, cols, rows):
    with path.open("w") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(cols)
        writer.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("binary", type=Path)
    ap.add_argument("--sizes", nargs="+", type=int, default=[1000, 10000, 100000, 1000000])
    ap.add_argument("--policies", nargs="+", default=["topkill", "divkill", "presweep_1_49"])
    ap.add_argument("--no-packs", action="store_true")
    ap.add_argument("--out", type=Path, default=Path("."))
    opts = ap.parse_args()
    scored, killed, pack_rows, examples = [], [], [], []
    for n in opts.sizes:
        board = Board(n)
        for policy in opts.policies:
            ret = run([opts.binary, str(n), "burnsq", policy, "trace"], check=True,
                      stderr=PIPE, stdout=PIPE, text=True)
            moves = [(x[0], int(x[2:])) for x in ret.stderr.splitlines()]
            reported = int(next(csv.DictReader(ret.stdout.splitlines()))["length"])
            assert reported == len(moves)
            score, kill, packs, e = replay(board, moves, n >= 10000 and not opts.no_packs)
            assert sum(score.values()) == reported
            scored.extend((n, policy, *key, value) for key, value in sorted(score.items()))
            killed.extend((n, policy, *key, value) for key, value in sorted(kill.items()))
            examples.extend((n, policy, *row) for row in e)
            for turn, c, witness in packs:
                keys = ["pack_stars", "lowered_stars", "no_double_stars", "pack_slot_incidences",
                        "lowered_slot_incidences", "no_double_slot_incidences", "fragmented_stars",
                        "fragmented_targets", "component_credit"]
                pack_rows.append((n, policy, turn, *(str(c[k]) for k in keys), str(witness)))
            print(n, policy, reported, flush=True)
    write(opts.out/"root_scores.csv", ["N","S","seat","root","shell","actual_plays"], scored)
    write(opts.out/"cross_kills.csv", ["N","S","blocker","above_sqrt","victim_root",
          "multiple_roots_hit","upper_kills"], killed)
    write(opts.out/"cross_examples.csv", ["N","S","ply","d","upper_kills","distinct_roots",
          "minimum_victim","maximum_victim"], examples)
    if not opts.no_packs:
        write(opts.out/"pack_loss.csv", ["N","S","plies","pack_stars","lowered_stars","no_double_stars",
              "pack_targets","lowered_targets","no_double_targets","fragmented_stars","fragmented_targets",
              "component_credit","first_witness"], pack_rows)


if __name__ == "__main__":
    main()
