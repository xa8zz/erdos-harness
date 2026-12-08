"""Independently route the high profiles and apply the two integer witnesses."""

import gzip
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path


BASE = F(60115506255267880925256328549, 30068959851997238000000000000)
REFINED = F(13457427570007428899886731596721, 6733334164840202402000000000000)
N = 4662
Q = 10**12


def overlaps(p, q):
    return max(p[0], q[0]) < min(p[1], q[1])


def interval(i, n):
    return F(i, n), F(i + 1, n)


def matches(a, b):
    if a[0] != b[0]:
        return False
    return all((x == y if x is None or y is None else overlaps(x, y))
               for x, y in zip(a[1:], b[1:]))


def high_rows(root):
    load = lambda p: json.loads((root / p).read_text())
    base = load("quotient_chart/v2/highrows-v2.json")
    fine = load("quotient_chart/v3/highrows-v3-prime-fine.json")
    tail = load("quotient_chart/tail3/rank-ge5-rows.json")
    prime = [F(x, 144) for x in (0, 1, 3, 6, 12, 24, 40, 60, 72)]
    source = []
    for kind, i, *other in base["profiles"]:
        if kind == "high":
            source.append((kind, interval(i, 12)))
        elif kind == "dimer":
            source.append((kind, interval(i, 12), interval(other[0], 9)))
        else:
            assert kind == "prime"
            source.append((kind, (prime[i], prime[i + 1]),
                           interval(other[0] - 1, 6) if other[0] else None))
    target = [("high", interval(i, 12)) for i in range(6)]
    target.extend(("dimer", interval(i, 96), interval(j, 96))
                  for i in range(48) for j in range(32))
    target.extend(("prime", interval(i, 480), interval(j - 1, 24) if j else None)
                  for i in range(240) for j in range(13))
    assert len(target) == N
    overlap = [[i for i, b in enumerate(source) if matches(a, b)] for a in target]
    assert min(map(len, overlap)) > 0
    v2 = [[max(row[i] for i in indices) for indices in overlap] for row in base["composite_rows"]]
    new = [row.copy() for row in v2]
    rect = [tuple(map(F, v)) for v in fine["bounds"]]
    oldtail = list(map(int, (root / "quotient_chart/v2/tail-combined.out").read_text().split()))
    assert fine["tail"] == oldtail
    for j, a in enumerate(target):
        if a[0] != "prime" or a[2] is None or a[2][1] > F(1, 6):
            continue
        fine_rows = [i for i, (x, y, z, w) in enumerate(rect)
                     if overlaps(a[1], (x, y)) and overlaps(a[2], (z, w))]
        assert fine_rows
        for k in range(6):
            new[k][j] = min(new[k][j], max(fine["upper"][k][i] for i in fine_rows))
    for k, row in enumerate(new):
        gain = max(0, oldtail[k] - tail["rows"][k])
        new[k] = [v - gain for v in row]
    assert min(map(min, new)) >= 0
    return [list(enumerate(row)) for row in v2], [list(enumerate(row)) for row in new]


def main(root, cache):
    root = Path(root)
    v2, ref = high_rows(root)
    witness = json.loads((root / "three-fifths-witness.json").read_text())
    weights = witness["weights"]
    assert len(weights) == N and min(weights) > 0
    low, sha = [], hashlib.sha256()
    with gzip.open(cache, "rb") as f:
        stamp = json.loads(f.readline())
        assert stamp[:13] == ["3/5", 5760, 240, 6, 12, 32, 48, 7, 2, False, 2, True, False]
        for i, line in enumerate(f):
            if i < 6:
                continue
            sha.update(line)
            raw = line.split()
            assert len(raw) == N
            sparse = [(j, int(x)) for j, x in enumerate(raw) if x != b"0"]
            assert all(v > 0 for _, v in sparse)
            low.append(sparse)
    assert len(low) == N - 6 and sha.hexdigest() == witness["low_digest"]
    dot = lambda rows, w: [sum(v * w[i] for i, v in row) for row in rows]
    ceiling = lambda acts, w: max(F(a, Q*b) for a, b in zip(acts, w))
    r = ceiling(dot(ref + low, weights), weights)
    assert r == F(witness["ratio"]) == REFINED < 2
    rows = v2 + low
    scale = 10**30
    w = [scale] * N
    for _ in range(28):
        y = dot(rows, w)
        h = max(y)
        w = [max(1, a*scale//h) for a in y]
    assert ceiling(dot(rows, w), w) == BASE < 2
    assert 21**7*r.numerator**23993 < 2**24000*r.denominator**23993
    print("low-row SHA-256:", sha.hexdigest())
    print("positive coordinates:", len(weights), "nonzero low entries:", sum(map(len, low)))
    print("v2:", BASE, "refined:", r)
    print("exact Hölder test at 48007/80000: PASS")


if __name__ == "__main__":
    main(*sys.argv[1:])
