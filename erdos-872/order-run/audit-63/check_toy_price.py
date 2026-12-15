"""Compare the production price matrix with exact finite two-head packings."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd
from os import environ
from pathlib import Path
from struct import pack as binary
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

temp = TemporaryDirectory()
root = Path(temp.name)
source = Path(__file__).resolve().parents[1] / "m1-exact/lower_quad_certificate"
src = source
wd = root / "toy"
wd.mkdir(exist_ok=True)
Q = 10**9
atoms = [(384,), (220, 184), (180, 133, 119), (155, 131, 106, 81)]
U = [512 - sum(a) for a in atoms]
rows = [(211, 7, 3, 5), (101, 4, 2, 1)]


def xpack(xs):
    g = gcd(512**2, *xs)
    return pack(512**2 // g, tuple(x // g for x in xs))


@lru_cache(None)
def pack(budget, xs):
    if len(xs) == 1:
        return budget // xs[0]
    a, *tail = xs
    t = tuple(tail)
    return max(
        k * pack(budget - k * a, t) for k in range(1, 1 + (budget - sum(t)) // a)
    )


def logs_lower(k):
    q = F(1, 2 * k + 1)
    return sum(2 * q**n / n for n in range(1, 18, 2))


def charge(j, k):
    a, tail = atoms[j], atoms[k]
    whole = tuple(x * 512 for x in a) + tuple(x * U[j] for x in tail)
    charge = 0
    for m in range(1, len(whole) + 1):
        for ids in combinations(range(len(whole)), m):
            if len(ids) >= len(a) and ids[: len(a)] == tuple(range(len(a))):
                continue
            charge += logs_lower(xpack(tuple(whole[i] for i in ids)))
    return charge


def plo(x):
    return Q * x // 512


def phi(x):
    return -(-Q * x // 512)


def series():
    for j, a in enumerate(atoms):
        assert a[-1] > U[j] and all(
            x <= 512 - sum(a[: i + 1]) for i, x in enumerate(a[:-1])
        )
        endpoints = [j, plo(U[j]), phi(U[j])]
        for x in list(a) + [0] * (4 - len(a)):
            endpoints += [plo(x), phi(x)]
        yield endpoints + [1]


with (wd / "data").open("w") as out:
    print(len(atoms), file=out)
    for row in series():
        print(*row, file=out)
with (wd / "policy").open("w") as out:
    print(1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, file=out)
    for row in rows:
        print(*row, file=out)

check_call(
    [
        "g++",
        "-O2",
        "-Wall",
        "-Wextra",
        "-Werror",
        "-fopenmp",
        "-std=c++20",
        src / "tagcdf_quad.cpp",
        "-o",
        wd / "check",
    ]
)
tri = wd / "tri.chart"
tri.write_bytes(binary("<IB4I", 1, 1, phi(U[2]), *map(phi, atoms[2])))
quad = wd / "quad.chart"
rev = [F(512 - sum(atoms[3][:i]), y) * (1 << 28) for i, y in enumerate(atoms[3])]
quad.write_bytes(
    binary(
        "<9I",
        1,
        *[t.numerator // t.denominator for t in rev],
        *[-(-t.numerator // t.denominator) for t in rev],
    )
)

exact = [[charge(j, k) for k in range(4)] for j in range(4)]
args = [
    wd / "check",
    wd / "policy",
    wd / "data",
    "40",
    "10",
    "2",
    wd / "data",
    "2048",
    "160",
]
for with_charts in (False, True):
    extra = [tri] if with_charts else []
    env = {**environ, "M1_QUAD_CHART": str(quad)} if with_charts else environ
    matrix = check_output(args + extra, text=True, env=env)
    mass, *cost = [list(map(int, r.split())) for r in matrix.splitlines()]
    assert mass == [1] * 4
    worst = F(10**9)
    for age, rc in enumerate(cost):
        for j, c in enumerate(rc):
            w = rows[1 if j == 0 else 0]
            low = sum(x * y for x, y in zip(w, exact[j])) / sum(w)
            omitted = F(255 * 18, 8 * 19 * 3**19)
            gap = F(c, Q) - low - omitted
            assert gap >= 0
            worst = min(worst, gap)
    print(
        "Toy: production matrix dominates directed finite two-head optimal prices;",
        "16 rank-pair paths, 8 matrix entries, charts",
        with_charts,
        "minimum increase",
        float(worst),
    )
print("Toy: integer knapsack cache:", pack.cache_info())
