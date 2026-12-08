"""Join certified free and prime-only runs without imputing incomplete rows."""

import argparse
import csv
import sys


def exact_rows(path):
    with open(path) as f:
        return {(int(r["n"]), int(r["B"])): r for r in csv.DictReader(f) if r["status"] == "exact"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("free")
    p.add_argument("prime_only")
    args = p.parse_args()
    free, prime_only = exact_rows(args.free), exact_rows(args.prime_only)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("n", "B", "interacting", "faces3", "pairs3_share_face",
                     "E_P", "E_P_prime_only", "E_S", "E_S_prime_only",
                     "opener_P", "opener_P_prime_only"))
    for n, b in sorted(free.keys() & prime_only.keys(), key=lambda k: (k[1], k[0])):
        f, p = free[n, b], prime_only[n, b]
        geom = ("interacting", "faces3", "pairs3_share_face")
        assert all(f[k] == p[k] for k in geom)
        assert all(int(f[k]) <= int(p[k]) for k in ("E_P", "E_S"))
        writer.writerow((n, b, *(f[k] for k in geom), f["E_P"], p["E_P"], f["E_S"], p["E_S"],
                         f["opener_P"], p["opener_P"]))


if __name__ == "__main__":
    main()
