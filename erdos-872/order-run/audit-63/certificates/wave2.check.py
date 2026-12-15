#!/usr/bin/env python3
import gzip
import hashlib
import json
import sys
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import factorial
from pathlib import Path

if not __debug__:
    raise SystemExit("The certificate requires Python assertions; remove -O.")

Q = 10**12
S = 10**18
N = 4662
C0, C1 = F(3, 5), F(9, 10)
THETA = F(7, 24000)
BASE = F(60115506255267880925256328549, 30068959851997238000000000000)
REFINED = F(13457427570007428899886731596721, 6733334164840202402000000000000)
LOW_DIGEST = "e57d3ecedcf7439a93bf51ab513559f48eef5a8b6d843703a76b88769b8088d7"


def ceildiv(a, b):
    return -(-a // b)


def root_floor(x, n):
    v = 1 << ceildiv(x.bit_length(), n)
    while True:
        nxt = ((n - 1) * v + x // v**(n - 1)) // n
        if nxt >= v:
            assert v**n <= x < (v + 1)**n
            return v
        v = nxt


def power_floor(x, p, r):
    return root_floor(S**r * x.numerator**p // x.denominator**p, r)


def euler_lower(n):
    harmonic_upper = F(sum(ceildiv(S, k) for k in range(1, n + 1)), S)
    term = total = F(1)
    for k in range(1, 97):
        term *= harmonic_upper / k
        total += term
    exp_upper = total + (term * harmonic_upper / 97) / (1 - harmonic_upper / 98)
    return (S * n / exp_upper).__floor__()


def moment_upper(mesh=10000, end=9):
    h = euler_lower(10**6)
    cells = (end - 1) * mesh
    g = [S] * (cells + 1)
    for k in range(mesh, cells):
        g[k + 1] = g[k] + ceildiv(g[k + 1 - mesh], k)
    prim = [power_floor(F(2 * mesh + k, mesh), 9, 10) for k in range(cells + 1)]
    accum = 0
    for k in range(cells):
        w = prim[k + 1] - prim[k]
        assert w > 1
        gap = ceildiv(g[k + 1] * mesh, mesh + k) - h
        accum += gap * (w + 1 if gap >= 0 else w - 1)
    tail = F(end + 2, (end + 1) * factorial(end + 1))
    upper = F(10 * accum, 9 * S**2) + tail - F(h * power_floor(F(2), 9, 10), S**2) / C1
    assert upper < F(-21, 20) < -1
    return upper, upper / (1 + upper)


def opened_interval(i, denominator):
    return F(i, denominator), F(i + 1, denominator)


def overlap(a, b):
    return max(a[0], b[0]) < min(a[1], b[1])


def chart_data(root):
    def read(path):
        return json.loads((root / "quotient_chart" / path).read_text())

    base = read("v2/highrows-v2.json")
    fine = read("v3/highrows-v3-prime-fine.json")
    tail = read("tail3/rank-ge5-rows.json")
    assert base["Q"] == tail["denominator"] == Q
    assert [sum(xs) for xs in zip(tail["exact5"], tail["exact6"], tail["exact7"], tail["at_least8"])] == tail["rows"]
    assert sum(tail["rows"]) == tail["sum_numerator"]
    old = list(map(int, (root / "quotient_chart/v2/tail-combined.out").read_text().split()))
    assert old == fine["tail"]
    assert fine["upper"] == [[a+b+t for a,b in zip(x,y)] for x,y,t in zip(fine["rank3"],fine["rank4"],old)]

    vcuts = [F(x, 144) for x in (0, 1, 3, 6, 12, 24, 40, 60, 72)]
    profiles = []
    for kind, i, *o in base["profiles"]:
        if kind == "high":
            profiles.append((kind, opened_interval(i, 12), None))
        elif kind == "dimer":
            profiles.append((kind, opened_interval(i, 12), opened_interval(o[0], 9)))
        else:
            assert kind == "prime"
            profiles.append((kind, (vcuts[i], vcuts[i + 1]), opened_interval(o[0]-1, 6) if o[0] else None))
    assert len(set(profiles)) == len(profiles) == 56
    cols = [("high", opened_interval(i, 12), None) for i in range(6)]
    cols += [("dimer", opened_interval(i, 96), opened_interval(j, 96)) for i in range(48) for j in range(32)]
    cols += [("prime", opened_interval(i, 480), opened_interval(j-1, 24) if j else None) for i in range(240) for j in range(13)]
    assert len(cols) == N
    assert len(base["composite_rows"]) == len(fine["upper"]) == 6
    assert all(len(row) == len(profiles) for row in base["composite_rows"])
    rects = [(tuple(map(F, cell[:2])), tuple(map(F, cell[2:]))) for cell in fine["bounds"]]
    assert len(set(rects)) == len(rects) == 48 and all(len(row) == 48 for row in fine["upper"])
    assert set(rects) == {
        (opened_interval(i,48), w) for i in range(24) for w in ((F(), F(1,24)), (F(1,24), F(1,6)))
    }
    old_rows, new_rows = [[] for _ in range(6)], [[] for _ in range(6)]
    for kind, a, b in cols:
        idx = [j for j,(k,p,q) in enumerate(profiles)
               if k == kind and overlap(a,p) and (b is q if None in (b,q) else overlap(b,q))]
        minor = []
        if kind == "prime" and b is not None and b[1] <= F(1,6):
            minor = [j for j,(p,q) in enumerate(rects) if overlap(a,p) and overlap(b,q)]
            assert minor
        for i, row in enumerate(base["composite_rows"]):
            entry = max(row[j] for j in idx)
            best = min(entry, max(fine["upper"][i][j] for j in minor)) if minor else entry
            assert entry >= best >= old[i] >= 0
            old_rows[i].append(entry)
            new_rows[i].append(best - old[i] + min(old[i], tail["rows"][i]))
    print("refined high entries improved:", sum(a>b for x,y in zip(old_rows,new_rows) for a,b in zip(x,y)))
    return tuple([[(j, v) for j,v in enumerate(row) if v] for row in rows] for rows in (old_rows,new_rows))


def grid_support():
    m = 5760
    dimer_rows = set()
    tiles = 0
    for a in range(1, m//2):
        for i in range(max(0,m-2*(a+1)), min(m//3,ceildiv(m-a,2))):
            if max(6*i,6*m-12*(a+1)) >= min(6*(i+1),3*(m-a),2*m):
                continue
            assert max(1,(m-i-2)//2) <= a <= min(m//2-1,m-2*i-1)
            assert 2*(a+1)+i+1 >= m and m-i-a-2 > 0
            dimer_rows.add(6 + (a//60)*32 + i//60)
            tiles += 1
    assert tiles == 692640 and len(dimer_rows) == 216
    dx = 6 + 48*32
    dimer_columns = [6 + 32*j + k for j in range(48) for k in range(32)
                     if max(2*j,96-k-1) <= min(2*j+2,96,192-4*k)]
    assert len(dimer_columns) == 239
    prime_columns = list(range(dx,N))
    nonprime_columns = list(range(6)) + dimer_columns
    all_columns = nonprime_columns + prime_columns
    prime_categories = [nonprime_columns] + [list(range(dx+k*260,dx+(k+1)*260)) for k in range(12)]
    print("positive-area dimer tiles:", tiles, "dimer rows:", len(dimer_rows),
          "possible dimer columns (including boundary):", len(dimer_columns))
    return [all_columns if i in dimer_rows else [] for i in range(6,dx)] + prime_categories*240


def low_rows(root, path):
    source_hash = hashlib.sha256((root/"locked_transfer.cpp").read_bytes() + (root/"quotient_low.hpp").read_bytes()).hexdigest()
    digest = hashlib.sha256()
    rows = []
    support = grid_support()
    with gzip.open(path, "rb") as raw:
        stamp = json.loads(next(raw))
        assert stamp == ["3/5",5760,240,6,12,32,48,7,2,False,2,True,False,source_hash]
        for i, line in enumerate(raw):
            vals = line.split()
            assert len(vals) == N
            if i < 6:
                assert set(vals) == {b"0"}
                continue
            digest.update(line)
            row = [(j,int(z)) for j,z in enumerate(vals) if z != b"0"]
            assert all(v>0 for _,v in row)
            assert [j for j,_ in row] == support[i-6], i
            rows.append(row)
    assert len(rows) == N - 6 and sum(map(len, rows)) == 1534440
    assert digest.hexdigest() == LOW_DIGEST
    print("low source stamp:", source_hash)
    print("low rows, nonzeros, row-text SHA-256:", len(rows), sum(map(len,rows)), digest.hexdigest())
    return rows


def ratio(rows, w):
    assert len(rows) == len(w) == N and all(type(x) is int and x > 0 for x in w)
    scores = [F(a, Q*x) for a,x in zip(action(rows,w),w)]
    top = max(scores)
    return top, scores.index(top)


def action(rows, w):
    return [sum(v*w[j] for j,v in row) for row in rows]


def iterate(rows):
    scale = 10**30
    w = [scale]*N
    for _ in range(28):
        values = action(rows,w)
        top = max(values)
        w = [max(1, scale*a//top) for a in values]
    return w


def holder(r):
    b, u = moment_upper()
    p, q = THETA.numerator, THETA.denominator
    end = (1-THETA)*C0 + THETA*C1
    assert end == F(48007,80000)
    assert 21**p * r.numerator**(q-p) < 2**q * r.denominator**(q-p)
    assert u.numerator**p * r.numerator**(q-p) < 2**q * u.denominator**p * r.denominator**(q-p)
    assert u < F(5243, 250)
    assert 5243 * r.numerator**3424 < 250 * 2**3425 * r.denominator**3424
    assert C0 + (C1 - C0) / 3425 == F(20553, 34250) > end
    print("independent B(9/10) upper:", b)
    print("independent M(9/10) upper:", u, "≈", decimal(u))
    print("21-based whole-word base upper ≈", decimal(r, 1-THETA)*decimal(F(21), THETA))
    print("whole-word Hölder at", end, "PASS (integer tests)")
    print("sharper whole-word bound at 20553/34250 PASS (integer tests)")


def decimal(x, p=F(1)):
    with localcontext() as ctx:
        ctx.prec = 28
        return (Decimal(x.numerator)/x.denominator)**(Decimal(p.numerator)/p.denominator)


def main(root, low, published_witness):
    old, refined = chart_data(root)
    shared = low_rows(root, low)
    for name, rows, expected in (("v2",old+shared,BASE),("refined",refined+shared,REFINED)):
        w = iterate(rows)
        bound, row = ratio(rows,w)
        print(name, "regenerated ratio:", bound, "≈", decimal(bound), "max row:", row)
        assert bound < 2
        if name == "refined":
            proof = json.loads(published_witness.read_text())
            assert [proof[k] for k in ("c","grid","bins","memory","dimer_bins","dimer_types","degree","low_digest")] == [
                "3/5",5760,240,12,32,48,7,LOW_DIGEST]
            published, active = ratio(rows,proof["weights"])
            assert published == F(proof["ratio"]) == expected < 2
            assert w == proof["weights"]
            print("published witness ratio:", published, "max row:", active, "weights exactly recreated:", w == proof["weights"])
            holder(published)
        else:
            assert bound == expected


if __name__ == "__main__":
    if sys.argv[1:] == ["--moment-only"]:
        holder(REFINED)
    else:
        assert len(sys.argv) == 4
        main(*map(Path,sys.argv[1:]))
