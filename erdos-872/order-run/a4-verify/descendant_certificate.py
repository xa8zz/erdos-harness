"""Exact endpoint for descendant-root pricing; uses the pinned A2 interval routine."""

from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
from subprocess import check_output


def main():
    ap = ArgumentParser()
    ap.add_argument("--c", type=F, default=F(48, 100))
    ap.add_argument("--mesh", type=int, default=120000)
    args = ap.parse_args()
    root = Path(__file__).resolve().parent
    src = check_output(
        ["git", "show", "afc662a:erdos-872/order-run/a2-upper/buchstab_certificate.py"], cwd=root
    )
    api = {"__name__": "pinned_a2"}
    exec(compile(src, "afc662a:buchstab_certificate.py", "exec"), api)
    c, m, end, K = args.c, args.mesh, 9, 12
    g, h = api["omega_cells"](m, end), api["euler_box"]()
    lo, hi = api["interval"](c, m, end, g, h)
    assert hi < -1
    Mhi = hi/(1+hi)
    Ilo = api["prime_moment"](c)[0]
    I1hi = api["prime_moment"](c-1)[1]
    _, twohi = api["power_two_box"](c)
    k = 80
    adj = sum(F(1, 4**j)/(2*j+1-c) for j in range(k)) + F(4, 3*4**k)/(2*k+1-c)
    adj *= F(twohi, api["SCALE"])
    gamma = adj + F(1, 2**(K-1))*I1hi + (Mhi-Ilo)/(2*(1-F(1, 4**K)))
    print("c, K:", c, K, "M <=", float(Mhi), "Gamma_K <=", float(gamma))
    assert gamma < F(1994, 1000) and Mhi < 3
    # Uniform per-block slack still leaves room for all the cutoff/floor errors.
    # D=2500 is arbitrary; this is a deliberately conservative certificate.
    D = 2500
    assert F(3, 2)**(K-1) * F(997, 1000)**(D-K+1) < F(1, 5)
    print(f"D={D}: bounded-depth coefficient < 1/5 before arithmetic error")


if __name__ == "__main__":
    main()
