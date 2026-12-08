"""Summarize a complete deterministic policy matrix without calling it minimax."""

import argparse
import csv
import itertools
import math
import pathlib
import statistics


def fit(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    beta = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
    return -beta, math.exp(my-beta*mx)


def analyze(src, out):
    with open(src) as f:
        rows = list(csv.DictReader(f))
    grid = {}
    families = {}
    for r in rows:
        n = int(r["n"])
        pair = r["P"], r["S"]
        values = grid.setdefault(n, {})
        if pair in values:
            raise ValueError((n, pair, "duplicate row"))
        values[pair] = int(r["length"])
        families[n, *pair] = r
    srows, curves = [], {}
    for n, values in sorted(grid.items()):
        ps = sorted({p for p, _ in values})
        ss = sorted({s for _, s in values})
        if set(values) != set(itertools.product(ps, ss)):
            raise ValueError((n, "incomplete grid"))
        floor, p = max((min(values[p, s] for s in ss), p) for p in ps)
        ceil, s = min((max(values[p, s] for p in ps), s) for s in ss)
        z, h = math.log(n), math.log(math.log(n))
        srows.append(dict(n=n, P_maximin=p, S_minimax=s, matrix_maximin=floor, matrix_minimax=ceil,
                          density=floor/n, ratio_n_over_log=floor*z/n,
                          ratio_h1=floor*z/n/h, ratio_h2=floor*z/n/h**2,
                          ratio_alpha_half=floor*z**.5/n, ratio_alpha_075=floor*z**.75/n,
                          ratio_loglog_power1=floor*h/n))
        for pair, t in values.items():
            curves.setdefault(pair, []).append((n, t))
        curves.setdefault(("matrix", "maximin"), []).append((n, floor))
    def write(name, data):
        with open(out / name, "w") as f:
            w = csv.DictWriter(f, fieldnames=data[0].keys())
            w.writeheader()
            w.writerows(data)
    write("matrix_summary.csv", srows)
    fits = []
    for (p,s), points in curves.items():
        points = [(n,l) for n,l in points if n >= 10_000]
        x = [math.log(math.log(n)) for n,_ in points]
        y = [math.log(l/n) for n,l in points]
        alpha, constant = fit(x,y)
        c, constant2 = fit([math.log(t) for t in x],y)
        fits.append(dict(P=p,S=s,from_n=points[0][0],to_n=points[-1][0],n_points=len(x),
                         alpha_log_model=alpha,C_log_model=constant,
                         c_loglog_model=c,C_loglog_model=constant2))
    write("fit.csv", fits)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("tournament", type=pathlib.Path)
    ap.add_argument("output", type=pathlib.Path, nargs="?", default=pathlib.Path("."))
    args = ap.parse_args()
    analyze(args.tournament, args.output)
