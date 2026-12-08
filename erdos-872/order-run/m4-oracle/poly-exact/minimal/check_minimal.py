#!/usr/bin/env python3
import argparse
from collections import deque
import csv
from functools import cache
from pathlib import Path
import random
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check import neighborhoods


def vertices(board):
    while board:
        bit = board & -board
        board ^= bit
        yield bit.bit_length() - 1


def engine(degree, extra=0):
    closed = neighborhoods(degree)
    full = ((1 << len(closed)) - 1) & ~3
    closed.extend(1 << p for p in range(len(closed), len(closed) + extra))
    below = [nb & ((1 << p) - 1) for p, nb in enumerate(closed)]

    def actions(board, short, restricted):
        return (p for p in vertices(board) if not (short and restricted and below[p] & board))

    @cache
    def value(board, short, restricted):
        if not board:
            return 0
        return 1 + (min if short else max)(
            value(board & ~closed[p], not short, restricted) for p in actions(board, short, restricted))

    return full, closed, actions, value


def witness(full, closed, actions, value, starter, history_restricted, local=True):
    queue = deque([(full, starter, ())])
    seen = {(full, starter)}
    while queue:
        board, short, path = queue.popleft()
        if not local:
            unrestricted = value(board, short, False)
            restricted = value(board, short, True)
            if unrestricted < restricted:
                return path, short, unrestricted, restricted
        elif short and board:
            available = {p: 1 + value(board & ~closed[p], False, False) for p in vertices(board)}
            legal = set(actions(board, short, True))
            if min(available.values()) < min(available[p] for p in legal):
                return path, tuple(vertices(board)), available, tuple(sorted(legal)), value(board, True, True)
        for p in actions(board, short, history_restricted):
            child = board & ~closed[p], not short
            if child not in seen:
                queue.append((*child, (*path, p)))
                seen.add(child)
    return None


def check_full(exe, degree):
    full, closed, actions, value = engine(degree)
    pairs = []
    for short in (False, True):
        side = 'S' if short else 'P'
        expected = {p: 1 + value(full & ~closed[p], not short, True)
                    for p in actions(full, short, True)}
        result = subprocess.check_output([exe, str(degree), 'openings', side], text=True)
        observed = {}
        for m, s, p, length, _ in csv.reader(result.splitlines()):
            assert int(m) == degree and s == side and int(p) not in observed
            observed[int(p)] = int(length)
        assert observed == expected, (degree, side, observed, expected)
        root = value(full, short, True)
        assert root == (min if short else max)(expected.values())
        pairs.append((root, value(full, short, False)))
        for constrained in (False, True):
            found = witness(full, closed, actions, value, short, constrained)
            if degree <= 3:
                assert found is None
            elif degree == 4 and not short:
                history, live, option_values, legal, restricted = found
                if constrained:
                    assert history == (4, 11, 5, 13, 21) and live == (6, 9, 14, 18, 19, 25, 31)
                    assert min(option_values.values()) == 4
                    assert min(option_values[p] for p in legal) == restricted == 6
                else:
                    assert history == (4, 5, 21) and min(option_values.values()) == 7
                    assert min(option_values[p] for p in legal) == 8 and restricted == 9
                early = witness(full, closed, actions, value, short, constrained, local=False)
                assert early == (((8, 11, 15, 13), False, 8, 9) if constrained else ((8, 15), False, 11, 12))
                print(f'M=4 earlier whole-continuation failure: {early}', flush=True)
            print(f'M={degree} {side}-start reachable local failure, '
                  f'history={"restricted" if constrained else "unrestricted"}: {found}', flush=True)
    print(f'M={degree}: restricted/unrestricted root pairs (P, S) {pairs}; '
          f'raw played states {value.cache_info().currsize}', flush=True)


def check_positions(exe, degree, rng, samples):
    _, closed, _, value = engine(degree, 4)
    end = len(closed) - 4
    positions = [(True, 0, [2, 3, 6]), (True, 1, [2, 4, 6])] if degree >= 2 else []
    for _ in range(samples):
        count = rng.randrange(min(17, end - 2) + 1)
        choices = list(range(2, end))
        if rng.randrange(2):
            rng.shuffle(choices)
            choices.sort(key=lambda p: closed[p].bit_count(), reverse=True)
            choices = choices[:max(count, len(choices) // 2)]
        live = rng.sample(choices, count)
        neutral = rng.randrange(4)
        positions.extend((short, neutral, live) for short in (False, True))
    expected = []
    rows = []
    for short, neutral, live in positions:
        board = sum(1 << p for p in live) | (((1 << neutral) - 1) << end)
        expected.append(value(board, short, True))
        rows.append(' '.join(map(str, ['S' if short else 'P', neutral, *live])))
        value.cache_clear()
    result = subprocess.run([exe, str(degree), 'positions', 'P'], text=True, check=True,
                            input='\n'.join(rows) + '\n', stdout=subprocess.PIPE)
    observed = list(map(int, result.stdout.splitlines()))
    assert observed == expected, [(r, a, b) for r, a, b in zip(rows, observed, expected) if a != b]
    print(f'M={degree}: raw recursion matched {len(rows)} induced positions', flush=True)


def check_spectra(exe):
    here = Path(__file__).resolve().parent

    def load(filename):
        with filename.open() as handle:
            return {(int(r['degree']), r['starter'], int(r['opening'])): int(r['length'])
                    for r in csv.DictReader(handle)}

    unrestricted = load(here.parent / 'spectra.csv')
    recorded = load(here / 'spectra.csv')
    observed = {}
    for degree in range(1, 7):
        full, _, actions, _ = engine(degree)
        for side in 'PS':
            expected_labels = set(actions(full, side == 'S', True))
            result = subprocess.check_output([exe, str(degree), 'openings', side], text=True)
            labels = set()
            for m, s, p, length, _ in csv.reader(result.splitlines()):
                assert int(m) == degree and s == side and int(p) not in labels
                labels.add(int(p))
                observed[degree, side, int(p)] = int(length)
            assert labels == expected_labels
    assert observed == recorded
    disagreements = {key: (unrestricted[key], got) for key, got in observed.items() if got != unrestricted[key]}
    assert disagreements == {(6, 'P', 18): (37, 38), (6, 'P', 126): (37, 38),
                              (6, 'P', 42): (30, 31), (6, 'P', 63): (30, 31)}
    print('All 295 legal labelled opening values replayed; exactly four differ from unrestricted', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('solver')
    parser.add_argument('--full', type=int, default=4)
    parser.add_argument('--samples', type=int, default=75)
    args = parser.parse_args()
    check_spectra(args.solver)
    for m in range(1, args.full + 1):
        check_full(args.solver, m)
    rng = random.Random(872)
    if args.samples:
        for m in range(1, 8):
            check_positions(args.solver, m, rng, args.samples)
