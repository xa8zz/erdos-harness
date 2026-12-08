"""Exhaust all carriers in the rank-four twin-star chain-potential example."""

from itertools import combinations


def check(n=12):
    k = 4
    cores = [set(range(3)), set(range(3, 6))]
    stars = [
        [c | {6 + s * n + i} for i in range(n)]
        for s, c in enumerate(cores)
    ]
    atoms = range(6 + 2 * n)

    # A random maximal chain of proper faces (ranks 1,2,3) has one
    # unprotected 3-face. In eighths its bank is 4; capturing that
    # face with probability 1/4 raises the average from 4 to 5.
    before = 8 * n
    best = -1
    count = 0
    gain = [0, 0, 0, 1, 4]
    for size in range(k + 1):
        for carrier in combinations(atoms, size):
            p = frozenset(carrier)
            replies = []
            for s, c in enumerate(cores):
                if c <= p:
                    continue
                # Shortener removes this star, or it already died if
                # Prolonger's integer divided its core. Grant both actual
                # move credits and don't even remove a scored surviving token.
                replies.append(16 + sum(4 + gain[len(p & t)] for t in stars[1 - s]))
            assert replies
            best = max(best, min(replies))
            count += 1
    assert best < before
    return count, before, best


if __name__ == "__main__":
    count, before, best = check()
    print(f"{count} possible carrier supports; bank in eighths: {before} -> at most {best}")
