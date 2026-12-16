#!/usr/bin/env python3
"""Check the native reverse-cell executable against an independent rational map."""

import argparse
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod
from os import environ
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


Q = 10**9
PS = 10**24
MS = 10**16


def shape(x):
    t = [1 + x[-1]]
    for s in reversed(x[:-1]):
        t.append(2 + s * (t[-1] - 1))
    t.reverse()
    residual = F(1)
    costs = []
    for k in t:
        costs.append(residual / k)
        residual -= costs[-1]
    return t, costs, residual


@cache
def pow_bounds(x, e):
    p, d = e.numerator, e.denominator
    assert 0 <= x <= 1 and e > 0
    target = PS**d * x.numerator**p // x.denominator**p
    l, h = 0, PS + 1
    while h - l > 1:
        k = (l+h)//2
        if k**d <= target:
            l = k
        else:
            h = k
    return F(l, PS), F(h, PS)


def mass_cap(ranges, grids, c):
    e = 1 - F(c)
    x, y = ranges[-1]
    tl = shape(tuple(a for a,b in ranges))[0]
    th = shape(tuple(b for a,b in ranges))[0]
    z = (y * pow_bounds(y,e)[1] - x * pow_bounds(x,e)[0]) / (1 + e)
    z *= pow_bounds(1/(1+x),e)[1]
    z *= pow_bounds(1 - 1/tl[0],e)[1] / (tl[0] - 1)
    for t in th[1:-1]:
        z *= pow_bounds(1 - 1/t,e)[1]
    return z / prod(grids[:-1])


def inspect(root, r, grids, c, clip, tmp):
    n = prod(grids)
    tab = tmp / "tables"
    with tab.open("wb") as fp:
        run(["python3", "-B", root / "reverse_upper_tables.py", c, "96", str(grids[-1]), "5"],
            check=True, stdout=fp)
    mode = {**environ, "M1_HIGH_FINE_SHAPES": "1"}
    mode.pop("M1_HIGH_CLIP_LARGEST", None)
    if clip:
        mode["M1_HIGH_CLIP_LARGEST"] = "1"
    head, *lines = run([tmp / "reverse", tab, str(r), *map(str, (*grids, *((1,) if r == 3 else ()))), "rel"],
                       check=True, env=mode, capture_output=True, text=True).stdout.splitlines()
    assert int(head) == len(lines) == n
    points = splits = masses = 0
    for i, line in enumerate(lines):
        k = i
        ranges = []
        for g in grids:
            x, k = k % g, k // g
            ranges.append((F(x, g), F(x + 1, g)))
        assert k == 0
        _, ul, uh, *rest = map(int, line.split())
        slots, mass, shares = rest[:8], rest[8], rest[9:9+2*r]
        bins = rest[9+2*r:]
        assert mass > 0 and len(bins) == (6 if clip else 0)
        assert all(z == 0 for z in slots[2*r:])
        if i % (n//11) == 0 or i == n-1:
            assert mass >= mass_cap(ranges, grids, c)*MS
            masses += 1
        for x in (*product(*ranges), tuple((a+b)/2 for a,b in ranges)):
            t, costs, residual = shape(x)
            assert costs == sorted(costs, reverse=True)
            assert ul <= residual*Q <= uh
            assert all(slots[2*j] <= p*Q <= slots[2*j+1] for j,p in enumerate(costs))
            assert all(shares[2*j] <= Q/s <= shares[2*j+1] for j,s in enumerate(t))
            points += 1
        if clip:
            s0, s1 = ranges[0]
            tl, th = shape(tuple(l for l,h in ranges))[0], shape(tuple(h for l,h in ranges))[0]
            hits = 0
            for j in range(6):
                low = (F(12, j+1) - 2)/(th[1] - 1)
                high = (F(12, j) - 2)/(tl[1] - 1) if j else F(1)
                slab = max(0, min(s1,high)-max(s0,low))/(s1-s0)
                assert mass * slab <= bins[j] <= mass
                hits += slab > 0
            splits += hits > 1
    print(f"c={c} rank={r} cells={n} rational points={points} independent masses={masses} clipped-straddling={splits}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    root = args.source.resolve()
    with TemporaryDirectory() as td:
        tmp = Path(td)
        run(["g++", "-O2", "-std=c++20", "-Wall", "-Wextra", "-Werror",
             root / "reverse_upper_cells.cpp", "-o", tmp / "reverse"], check=True)
        for c, clip in ((".601", False), (".6015625", True)):
            inspect(root, 3, (7,5,8), c, clip, tmp)
            inspect(root, 4, (7,5,3,8), c, clip, tmp)
