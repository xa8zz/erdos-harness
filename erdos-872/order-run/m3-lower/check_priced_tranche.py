"""Finite exact checks of threshold separation and the priced high-round step."""

from fractions import Fraction as F
from itertools import combinations, product


def tranches():
    q, cap = 8, 2
    delta, gap = F(1, 10), F(1, 200)
    levels = [F(i, 100) for i in range(100, 551)]
    tested = 0
    for i in range(q + 1):
        for j in range(q - i + 1):
            for k in range(q - i - j + 1):
                w = [1] * i + [2] * j + [3] * k + [4] * (q - i - j - k)
                assert any(
                    all(x <= (1 - gap) * t or x >= (1 + gap) * t for x in w)
                    and sum(x for x in w if x <= (1 - gap) * t) >= (1 + delta) * cap * t
                    for t in levels
                )
                tested += 1
    return tested


def high_steps():
    groups = ((0, 1, 2), (3, 4), (5, 6))
    group = {i: g for g in groups for i in g}
    b = 2
    w = (8, 8, 8, 7, 7, 3, 3)
    edges = [frozenset(e) for e in product(*groups) if sum(e) % 3 != 1]
    high = {i for i, wi in enumerate(w) if wi >= 7}
    deg = max(sum(i in e for e in edges) for i in range(len(w)))
    scale = 8

    def phi(p, s):
        return sum(2 ** (3 - len((e & high) - p)) for e in edges if not e & s)

    tests = 0
    for status in product(range(3), repeat=len(w)):
        live = {i for i, x in enumerate(status) if x == 0}
        p = {i for i, x in enumerate(status) if x == 1}
        s = {i for i, x in enumerate(status) if x == 2}
        active = live & high
        if not active:
            continue
        start = phi(p, s)
        h = {v: phi(p | {v}, s) - start for v in active}
        anchor = max(active, key=lambda v: 2 * w[v] * deg * scale + h[v])
        others = (live & set(group[anchor])) - {anchor}
        boxes = [{anchor, v} for v in others] or [{anchor}]
        for box in boxes:
            for hit in live - box:
                gain = sum(w[v] for v in box)
                ordinary = (gain - b * w[hit]) * deg * scale
                delta = phi(p | box, s | {hit}) - start
                codeg = sum(sum({v, hit} <= e for e in edges) for v in box)
                fallback = (b - len(box)) * w[anchor] * deg * scale
                assert ordinary + delta + codeg * scale + fallback >= 0
                tests += 1
    return tests


if __name__ == "__main__":
    print("gap thresholds:", tranches(), "weight histograms")
    print("priced high-round inequalities:", high_steps())
