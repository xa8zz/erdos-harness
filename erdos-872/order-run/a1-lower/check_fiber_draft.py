"""Exact minimax for the disjoint drafting and crossed-prime examples."""

from functools import cache
from random import Random


def exact_value(ds):
    vertices = set()
    for d in ds:
        vertices.update(i for i in range(d.bit_length()) if d >> i & 1)
    cuts = {i: sum(1 << j for j, d in enumerate(ds) if d >> i & 1) for i in vertices}

    @cache
    def solve(live, captured, pro):
        if not live:
            return 0
        opts = [
            1 + solve(live ^ (1 << i), captured | d if pro else captured, not pro)
            for i, d in enumerate(ds) if live >> i & 1
        ]
        if pro:
            return max(opts)
        opts.append(solve(live, captured, True))
        for v, cut in cuts.items():
            if not (captured >> v & 1):
                opts.append(solve(live & ~cut, captured, True))
        return min(opts)

    return solve((1 << len(ds)) - 1, 0, True)


if __name__ == "__main__":
    rng = Random(872)
    for _ in range(220):
        groups = [
            [rng.randrange(1, 8) for _ in range(rng.randrange(1, 4))]
            for _ in range(rng.randrange(2, 4))
        ]
        union = [d << (3 * i) for i, group in enumerate(groups) for d in group]
        assert 2 * exact_value(union) >= sum(map(exact_value, groups))
    print("220 disjoint minimax products passed")
    for m in range(1, 4):
        slots = [(1 << i) | (1 << (m + j)) for i in range(m) for j in range(m)]
        val = exact_value(slots)
        print(f"grid {m}x{m}: isolated local sum {m * exact_value([1] * m)}, true exact {val}")
        if m == 3:
            assert val == 4
