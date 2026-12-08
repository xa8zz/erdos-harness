"""Check the shared old-low attack and first-repeat aligned union heredity."""

from itertools import product
from random import Random


def old_low():
    moves = [9914059, 5000011, 9998697, 5000077, 9998931, 31209]
    assert moves[::2] == [101 * 103 * 953, 101 * 3 * 32999, 103 * 3 * 32359]
    for i, x in enumerate(moves):
        assert 1 < x <= 10_000_000
        assert all(x % y and y % x for y in moves[:i])
    future = [251 * 101 * 103 * 3, 257 * 101 * 103 * 3]
    for x in future:
        assert 5_000_000 < x <= 10_000_000 and x % moves[-1] == 0
        assert all(x % y and y % x for y in moves[:-1])
    return len(moves), future


def width(budget, profile, i, costs, K, line):
    fixed = sum(c * (k if a == 2 else a) for j, (c, k, a) in enumerate(zip(costs, K, profile)) if j != i)
    fit = min(line, (budget - fixed) // (K[i] * costs[i]))
    return 0 if fit < 1 else 1 << (fit.bit_length() - 1)


def structural():
    costs, K, line = [2, 3, 5, 9], [2, 3, 2, 4], 16
    checked = crossed = 0
    for budget, current in product(range(48, 194, 7), product(range(3), repeat=4)):
        if 2 not in current:
            continue
        i = current.index(2)
        w = width(budget, current, i, costs, K, line)
        if not w:
            continue
        for old in product(*(range(x + 1) for x in current)):
            if old == current:
                continue
            for start in range(0, line, w):
                if old[i] < 2:
                    end = min(line, start + w)
                    packets = [range(p * K[i], (p + 1) * K[i]) for p in range(start, end)]
                    if old[i]:
                        for x in range(start * K[i], end * K[i]):
                            assert sum(x in H for H in packets) == 1
                    else:
                        assert packets
                else:
                    assert old.index(2) == i
                    v = width(budget, old, i, costs, K, line)
                    assert v >= w and start // v == (min(line, start + w) - 1) // v
                    crossed += w > 1
                checked += 1
    return checked, crossed


def chronology():
    rng = Random(872)
    checked = contrast = 0
    for _ in range(200):
        band_start = rng.randrange(1, 20)
        scales = [rng.randrange(band_start, 8 * band_start) for _ in range(4)]
        b = 8 * band_start
        nodes = sorted([rng.randrange(b, 100 * b) for _ in range(15)], reverse=True)
        for C in (2, 3, 4, 7):
            states = [y > C * b for y in nodes]
            assert states == sorted(states, reverse=True)
            for y in nodes:
                assert not (y > C * b) or all(y > C * x for x in scales)
                contrast += any(y > C * x for x in scales) and any(y <= C * x for x in scales)
                checked += 1
    return checked, contrast


if __name__ == "__main__":
    print(*old_low(), "legal moves and two shared victims")
    print(*structural(), "subset/group checks and strictly cross-packet cases")
    print(*chronology(), "band checks and axis-specific classifications that disagree")
