from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product


def band_caps():
    tested = 0
    for vertices in combinations_with_replacement(range(17), 3):
        pairs = list(combinations(vertices, 2))
        for left in range(33):
            for width in (1, 2, 3):
                positive = [(x, y) for x, y in pairs
                            if left <= x + y <= left + width and abs(x - y) > 4 * width]
                assert len(positive) <= 2
                tested += 1
    return tested


def all_guard_plays():
    points = tuple(range(5))
    edges = list(combinations(points, 2))
    tests = [sum(1 << edges.index(e) for e in combinations(v, 2))
             for v in combinations(points, 4)]
    full = (1 << len(edges)) - 1
    checked = set()

    @lru_cache(None)
    def play(p, s, pro):
        checked.add((p, s, pro))
        if p | s == full:
            assert all(p & t for t in tests)
            return 1
        free = [1 << i for i in range(len(edges)) if not ((p | s) >> i & 1)]
        if pro:
            def gain(edge):
                return sum(1 << (6 - (t & ~(p | s)).bit_count())
                           for t in tests if t & edge and not (t & p))
            edge = max(free, key=gain)
            return play(p | edge, s, False)
        return sum(play(p, s | edge, True) for edge in free)

    leaves = sum(play(0, prehit, starter) for prehit in (0, *(1 << i for i in range(10)))
                 for starter in (True, False))
    return len(checked), leaves


def proper_divisors():
    edges = ((0, 1), (0, 2), (1, 2))
    count = 0
    for edge_status in product(("live", "P", "S"), repeat=3):
        if edge_status[0] == "S" or edge_status[1] == "S" or edge_status[2] != "P":
            continue
        live_attackers = [e for e, status in zip(edges, edge_status) if status == "S"]
        assert not live_attackers
        triple_could_be_prior_s = all(status == "P" for status in edge_status)
        if edge_status[0] == "live" or edge_status[1] == "live":
            assert not triple_could_be_prior_s
        count += 1
    return count


if __name__ == "__main__":
    assert F(3, 4)**3 * F(2, 3)**3 == F(1, 8)
    assert F(1, 8) / 12 == F(1, 96)
    print("finite economic band caps", band_caps())
    print("guard graph states and complete plays", *all_guard_plays())
    print("pair/guard/terminal-divisor eligibility patterns", proper_divisors())
    print("empty/prepared ratio 1/8; original W^3 coefficient 1/96")
