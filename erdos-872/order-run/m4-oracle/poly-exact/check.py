#!/usr/bin/env python3
import argparse
import csv
import random
import subprocess
from functools import cache


def multiply(a, b):
    bits = 0
    for index in range(a.bit_length()):
        if (a >> index) & 1:
            bits ^= b << index
    return bits


def neighborhoods(m):
    end = 2 << m
    closed = [1 << i for i in range(end)]
    for a in range(2, end):
        for b in range(2, end):
            c = multiply(a, b)
            if c < end:
                closed[a] |= 1 << c
                closed[c] |= 1 << a
    return closed


def brute(closed):
    @cache
    def value(board, short):
        if not board:
            return 0
        options = []
        left = board
        while left:
            p = (left & -left).bit_length() - 1
            left ^= 1 << p
            options.append(value(board & ~closed[p], not short))
        return 1 + (min if short else max)(options)

    return value


def check_full(exe, m):
    closed = neighborhoods(m)
    value = brute(closed)
    board = sum(1 << p for p in range(2, len(closed)))
    rows = []
    for side in ('P', 'S'):
        short = side == 'S'
        expected = {p: 1 + value(board & ~closed[p], not short) for p in range(2, len(closed))}
        result = subprocess.run([exe, str(m), 'openings', side], check=True, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        observed = {}
        for degree, starter, p, length, _ in csv.reader(result.stdout.splitlines()):
            assert int(degree) == m and starter == side and int(p) not in observed
            observed[int(p)] = int(length)
        assert observed == expected, (m, side, observed, expected)
        rows.append((min if short else max)(expected.values()))
    print(f'M={m}: raw labelled brute matched both full spectra, roots={tuple(rows)}, '
          f'{value.cache_info().currsize} raw states', flush=True)


def check_positions(exe, m, rng, samples):
    raw_closed = neighborhoods(m)
    value = brute(raw_closed + [1 << i for i in range(len(raw_closed), len(raw_closed) + 6)])
    positions = []
    expected = []
    for _ in range(samples):
        k = rng.randrange(0, min(18, len(raw_closed) - 2) + 1)
        if rng.randrange(2):
            order = rng.sample(range(2, len(raw_closed)), len(raw_closed) - 2)
            order.sort(key=lambda p: raw_closed[p].bit_count(), reverse=True)
            vertices = rng.sample(order[:len(order) // 2], min(k, len(order) // 2))
        else:
            vertices = rng.sample(range(2, len(raw_closed)), k)
        mask = sum(1 << p for p in vertices)
        passes = rng.randrange(4)
        explicit = mask | (((1 << passes) - 1) << len(raw_closed))
        for short in (False, True):
            positions.append(' '.join(map(str, ['S' if short else 'P', passes, *vertices])))
            expected.append(value(explicit, short))
        value.cache_clear()
    result = subprocess.run([exe, str(m), 'positions', 'P', '0', '0', '18'], check=True, text=True,
                            input='\n'.join(positions) + '\n', stdout=subprocess.PIPE)
    observed = [int(line) for line in result.stdout.splitlines()]
    assert observed == expected, [(p, a, b) for p, a, b in zip(positions, observed, expected) if a != b]
    print(f'M={m}: brute matched {len(expected)} sampled positions with singleton passes', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('solver')
    parser.add_argument('--full', type=int, default=4)
    parser.add_argument('--samples', type=int, default=50)
    args = parser.parse_args()
    rng = random.Random(872)
    for degree in range(1, args.full + 1):
        check_full(args.solver, degree)
    if args.samples:
        for degree in range(1, 8):
            check_positions(args.solver, degree, rng, args.samples)
