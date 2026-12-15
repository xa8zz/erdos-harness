"""Exhaust the actual comparable-deletion tree; compare several payoffs, not policies."""

import argparse
from functools import cache


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def verify(n):
    board = range(2, n + 1)
    full = sum(1 << x for x in board)
    upper = sum(1 << x for x in board if 2 * x > n)
    odd = sum(1 << x for x in board if x % 2)
    down = {x: sum(1 << y for y in range(2, x) if x % y == 0) for x in board}
    up = {x: sum(1 << y for y in range(2 * x, n + 1, x)) for x in board}
    remove = {x: (1 << x) | down[x] | up[x] for x in board}

    def bank(live):
        ranks = [(down[t] & live).bit_count() for t in bits(upper & live)]
        scale = 1 << max(ranks, default=0)
        return sum(scale >> rank for rank in ranks), scale

    @cache
    def solve(live, prolonger):
        if not live:
            return (0, 0, 0, 0)
        optimum = max if prolonger else min
        lengths, scores, endpoints = [], [], []
        for x in bits(live):
            length, units, odds, top = solve(live & ~remove[x], not prolonger)
            lengths.append(1 + length)
            paid = (down[x] & live) | (int(prolonger) << x)
            score = (
                units + paid.bit_count(),
                odds + (paid & odd).bit_count(),
                top + (paid & upper).bit_count(),
            )
            scores.append(score)
            if live & (up[x] if prolonger else down[x]) == 0:
                endpoints.append(score)
        original = tuple(map(optimum, zip(*scores)))
        restricted = tuple(map(optimum, zip(*endpoints)))
        assert original == restricted, (n, live, prolonger, original, restricted)
        length = optimum(lengths)
        assert length >= 2 * original[2] - prolonger
        if prolonger:
            numerator, denominator = bank(live)
            assert numerator <= denominator * length
        return (length, *original)

    p, s = solve(full, True), solve(full, False)
    for mover in (False, True):
        assert solve(full, mover)[2] == solve(odd, mover)[1]
    assert p[1] >= s[1] == solve(odd, True)[1]
    for x in board:
        rest = full & ~remove[x]
        numerator, denominator = bank(rest)
        assert numerator <= denominator * solve(rest, True)[0]
        for prime in bits(full):
            if down[prime] or x % prime:
                continue
            survivors = [t for t in bits(upper) if t % prime]
            assert all((rest >> t) & 1 for t in survivors)
            scale = 1 << max((down[t].bit_count() for t in survivors), default=0)
            credit = sum(scale >> down[t].bit_count() for t in survivors)
            assert scale + credit <= scale * (1 + solve(rest, True)[0])
    exact_sum, scale = bank(full)
    assert (exact_sum, scale) == (
        sum(
            scale >> (sum(t % d == 0 for d in range(1, t + 1)) - 2)
            for t in range(n // 2 + 1, n + 1)
        ),
        scale,
    )
    return solve.cache_info().currsize, p[0], s[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=28)
    args = parser.parse_args()
    total = 0
    for n in range(2, args.through + 1):
        states, p, s = verify(n)
        total += states
        print(f"n={n:2}  P={p:2}  S={s:2}  states={states}")
    print(f"Verified {total} residual/mover states")
