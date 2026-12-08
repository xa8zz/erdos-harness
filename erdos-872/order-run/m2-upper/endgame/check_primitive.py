from fractions import Fraction as F
from itertools import combinations


def proper(n):
    return {i for i in range(1, n) if n % i == 0}


def run_game(N, moves):
    down, up = set(), set()
    for owner, n in moves:
        assert n not in down | up
        if owner == "P":
            assert all(v in up for v in range(2 * n, N + 1, n))
            down |= proper(n) | {n}
        else:
            assert proper(n) <= down
            up.update(range(n, N + 1, n))
        assert not down.intersection(up)


def packet_history():
    H, Y = F(201, 1000), F(201, 10000)
    products = [(i * ((1 - i * H) // Y), i, (1 - i * H) // Y)
                for i in range(1, 1 // H + 1)]
    assert max(products) == (58, 2, 29)
    assert H + 29 * Y + F(1, 10) < 1
    labels = range(1, 33)
    full_repeated = {frozenset((0, *p)) for p in combinations(labels, 29)}
    prior_down = {c - {v} for c in full_repeated for v in c}
    assert not full_repeated.intersection(prior_down)
    assert {frozenset((0, y)) for y in labels} <= {
        frozenset(m) for d in prior_down for m in combinations(d, 2)
    }
    assert all(all(c - {v} in prior_down for v in c) for c in full_repeated)
    return len(full_repeated)


if __name__ == "__main__":
    run_game(1000, [("P", 515), ("S", 997), ("P", 606), ("S", 505)])
    print(packet_history(), "fixed-row packet blockers have all proper statuses; maximal-lift replay passed")
