from functools import lru_cache
from itertools import combinations_with_replacement


@lru_cache(None)
def opt(xs, c):
    if not xs:
        return 1
    return max((k * opt(xs[1:], c - k * xs[0])
                for k in range(1, (c - sum(xs[1:])) // xs[0] + 1)), default=0)


def main():
    floors = 0
    packs = 0
    for t in range(2, 8):
        shapes = [s for k in range(1, 5) for s in combinations_with_replacement(range(1, t + 1), k)
                  if sum(s) == t]
        for s in shapes:
            for c in range(t, 4 * t + 2):
                m = c // t
                assert m * opt(s, c + t) >= (m + 1) * opt(s, c)
                floors += 1
        for case in combinations_with_replacement(shapes, 3):
            i, j, k = case
            for c in range(t, 3 * t + 3):
                a, b, d = (opt(s, c) for s in case)
                for c1 in range(c + 1):
                    for c2 in range(c + 1 - c1):
                        c3 = c - c1 - c2
                        lhs = opt(i, c1) * b * d + a * opt(j, c2) * d + a * b * opt(k, c3)
                        assert lhs <= a * b * d
                        packs += 1
    print("own-budget steps across mixed ranks", floors)
    print("three disjoint balanced signature/budget allocations", packs)


if __name__ == "__main__":
    main()
