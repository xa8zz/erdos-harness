#!/usr/bin/env python3
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import subprocess

from check import multiply, neighborhoods


def polynomial_signatures(m):
    end = 2 << m
    split = {}
    for a in range(2, end):
        for b in range(2, end):
            c = multiply(a, b)
            if c < end:
                split[c] = a, b
    factors = {}
    for p in range(2, end):
        if p in split:
            a, b = split[p]
            factors[p] = factors[a] + factors[b]
        else:
            factors[p] = (p,)
    prime_counts = Counter(p.bit_length() - 1 for p in range(2, end) if p not in split)
    assert [prime_counts[i] for i in range(1, m + 1)] == [2, 1, 2, 3, 6, 9, 18][:m]
    return {
        p: tuple(sorted((q.bit_length() - 1, e) for q, e in Counter(qs).items()))
        for p, qs in factors.items()
    }


def load(directory):
    with (directory / 'spectra.csv').open() as handle:
        spectra = defaultdict(dict)
        for row in csv.DictReader(handle):
            m, s, p, length = int(row['degree']), row['starter'], int(row['opening']), int(row['length'])
            assert s in {'P', 'S'} and p not in spectra[m, s] and length >= 1
            spectra[m, s][p] = length
    with (directory / 'decisions.csv').open() as handle:
        decisions = {}
        for row in csv.DictReader(handle):
            m, s, p, k, yes = int(row['degree']), row['starter'], int(row['opening']), int(row['threshold']), int(row['at_least'])
            assert s in {'P', 'S'} and yes in {0, 1} and (m, s, p, k) not in decisions
            decisions[m, s, p, k] = yes
    return spectra, decisions


def verify_two_move_covers(directory, signatures):
    closed = neighborhoods(7)
    board = ((1 << len(closed)) - 1) & ~3
    covered = set()
    bounds = []

    def vertices(mask):
        while mask:
            bit = mask & -mask
            mask ^= bit
            yield bit.bit_length() - 1

    def chain_cover(remaining):
        tails = 0
        for q in vertices(remaining):
            pred = closed[q] & tails
            tails ^= pred & -pred
            tails |= 1 << q
        return tails.bit_count()

    with (directory / 'two_move_covers.csv').open() as handle:
        for row in csv.DictReader(handle):
            p, s, bound = int(row['p_opening']), int(row['s_reply']), int(row['upper_bound'])
            assert 2 <= p < len(closed) and 2 <= s < len(closed) and not (closed[p] >> s) & 1
            covered.add(signatures[p])
            remaining = board & ~closed[p] & ~closed[s]
            assert bound == 2 + chain_cover(remaining)
            if row['four_move_bound']:
                adaptive = []
                for c in vertices(remaining):
                    left = remaining & ~closed[c]
                    order = sorted(vertices(left), key=lambda d: (-(closed[d] & left).bit_count(), d))
                    adaptive.append(min((4 + chain_cover(left & ~closed[d]) for d in order[:8]), default=3))
                bound = int(row['four_move_bound'])
                assert bound == max(adaptive)
            bounds.append(bound)
    assert covered == set(signatures.values())
    return max(bounds)


def verify(directory, spectra, decisions):
    roots = {}
    for m in range(1, 7):
        signatures = polynomial_signatures(m)
        for s in ('P', 'S'):
            spectrum = spectra[m, s]
            assert spectrum.keys() == signatures.keys()
            by_signature = {}
            for p, length in spectrum.items():
                signature = signatures[p]
                assert by_signature.setdefault(signature, length) == length
            roots[m, s] = (min if s == 'S' else max)(spectrum.values())
        print(f'M={m}: each labelled opening covered; roots {(roots[m,"P"], roots[m,"S"])}')
    for s in ('P', 'S'):
        exact = roots[6, s]
        assert decisions[6, s, 0, exact] == 1
        assert decisions[6, s, 0, exact + 1] == 0

    signatures = polynomial_signatures(7)
    for s in ('P', 'S'):
        checked = [((p, k), yes) for (m, side, p, k), yes in decisions.items() if m == 7 and side == s]
        lower = defaultdict(set)
        upper = defaultdict(set)
        direct_lows, direct_highs = [], []
        for (p, k), yes in checked:
            assert p in signatures or p == 0
            if p:
                (lower if yes else upper)[k].add(signatures[p])
            else:
                (direct_lows if yes else direct_highs).append(k if yes else k - 1)
        all_orbits = set(signatures.values())
        lows = direct_lows + [k for k, orbits in lower.items() if orbits and (s == 'P' or orbits == all_orbits)]
        highs = direct_highs + [k - 1 for k, orbits in upper.items() if orbits and (s == 'S' or orbits == all_orbits)]
        if s == 'P':
            highs.append(verify_two_move_covers(directory, signatures))
        lo, hi = max(lows, default=1), min(highs, default=len(signatures))
        assert lo <= hi
        print(f'M=7 {s}: certified interval [{lo}, {hi}] across {len(all_orbits)} opening orbits')
        if s == 'S':
            assert lo == hi == 52 and lower[52] == all_orbits


def replay(exe, decisions, jobs, lg):
    def evaluate(item):
        (m, s, p, k), expected = item
        result = subprocess.run([exe, str(m), 'threshold', s, str(p), str(k), str(lg)],
                                text=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        row = result.stdout.strip().split(',')
        assert row[:5] == [str(m), s, str(p), str(k), str(expected)], (item, row)

    with ThreadPoolExecutor(jobs) as pool:
        for _ in pool.map(evaluate, decisions.items()):
            pass
    print(f'Replayed {len(decisions)} exact threshold decisions')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--solver', help='replay each recorded threshold with this executable')
    parser.add_argument('--jobs', type=int, default=1)
    parser.add_argument('--tt-log2', type=int, default=23)
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    spectra, decisions = load(directory)
    verify(directory, spectra, decisions)
    if args.solver:
        replay(args.solver, decisions, args.jobs, args.tt_log2)
