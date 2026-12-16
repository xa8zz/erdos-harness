"""Check every clipped low cell, contact with the hierarchy and Mellin correction."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from m1_independent import Q, log_int


SCALE = 10**12
P = 12288
D = 3072
A = 72


def nextints(fp):
    return list(map(int, next(fp).split()))


def check_dimer(index, cell, budgets):
    i, j = divmod(index, A)
    assert cell[1] == Q*i//(3*D) and cell[2] == -(-Q*(i+1)//(3*D))
    den = 6*D*A
    assert len(budgets) == 5
    for u in (i, i+1):
        half = A*(3*D-u)
        delta = min(u, 3*D-3*u)
        for s in (j, j+1):
            a, b = half + delta*s, half - delta*s
            assert cell[3]*den <= Q*a <= cell[4]*den
            assert cell[5]*den <= Q*b <= cell[6]*den
            for cost, cap in zip((a, 2*a, b, 2*b, 3*b), budgets, strict=True):
                assert 0 <= cap <= 10**7 * Q
                if cap != 10**7 * Q:
                    assert cap * 2*A*u >= Q*(den-cost)


def mellin(radius, factors, amount):
    assert len(factors) == len(radius)
    for u, factor in set(zip(radius, factors)):
        assert 0 < factor <= SCALE and 0 < u <= Q//2
        log_inverse = log_int(SCALE)[1] - log_int(factor)[0]
        tilt = log_int(Q)[0] - log_int(u)[1]
        assert log_inverse * amount.denominator <= tilt * amount.numerator


def run(work):
    with (work / "low").open() as raw, (work / "clip").open() as inp:
        nf, ng, nt, n, mode = nextints(inp)
        assert (nf, ng, nt, n, mode) == (44864, 4864, 832, P+D*A, 6)
        assert int(next(raw)) == n + 192
        fine, intermediate, radii = {}, {}, [0]*nf
        for h in range(n):
            cell = nextints(raw)
            f, g, t, r, u, a, b, c, d, weight, *caps = nextints(inp)
            assert 0 <= f < nf and 0 <= g < ng and 0 <= t < nt
            assert fine.setdefault(f, g) == g and intermediate.setdefault(g, t) == t
            assert (u, a, b, c, d, weight) == (cell[1],cell[3],cell[5],0,0,cell[-1])
            assert cell[7] == cell[8] == 0 and weight > 0
            radii[f] = max(radii[f],cell[2])
            if h < P:
                assert r == 1 and b == 0 and not caps
                assert cell[1] == Q*h**3//(2*P**3) and cell[2] == -(-Q*(h+1)**3//(2*P**3))
            else:
                assert r == 2 and b > 0
                check_dimer(h-P, cell, caps)
        for _ in range(192):
            assert nextints(raw)[8] > 0
        assert not raw.read().strip()
        assert len(fine) == nf and len(intermediate) == ng and len(set(intermediate.values())) == nt
        ny, nz = nextints(inp)
        assert (ny, nz) == (-132, 25) and int(next(inp)) == 1598
        for _ in range(1598):
            group, rank, residual, *costs = nextints(inp)
            assert rank in (3,4) and 0 <= group < 6 and 0 <= residual <= Q//4 and len(costs) == 4
        y, z = nextints(inp), nextints(inp)
        assert len(y) == nf+1604 and len(z) == nt+6
        assert set(y) == set(range(-ny)) and set(z) == set(range(nz))
        for _ in range(-ny*nz):
            caps = nextints(inp)
            assert len(caps) == 1610 and min(caps) >= 0
        radii.extend([Q//4]*1604)
        start = F(".60122")
        mellin(radii, nextints(inp), F(77,128)-start)
        assert int(next(inp)) == 6
        for q in [".60118",".60114",".60110",".60107",".60104",".60102"]:
            mellin(radii, nextints(inp), start-F(q))
        assert not inp.read().strip()
        print(n, "low rows;", 4*5*D*A, "dimer corner tests;", 7*len(radii), "Mellin factors")


if __name__ == "__main__":
    run(Path(argv[1]))
