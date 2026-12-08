"""Search exact integer donors for overbudget subfamilies liftable to generic edges."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import prod


@cache
def capacity(edge, budget):
    if not edge:
        return 1
    x, *tail = edge
    return max((j * capacity(tuple(tail), budget - j * x)
                for j in range(1, 1 + (budget - sum(tail)) // x)), default=0)


def rank(rows):
    echelon = {}
    for row in rows:
        v = list(map(Q, row))
        while any(v):
            i = next(j for j, a in enumerate(v) if a)
            if i not in echelon:
                echelon[i] = [a / v[i] for a in v]
                break
            v = [a - v[i] * b for a, b in zip(v, echelon[i])]
    return len(echelon)


def liftable(edges):
    vertices = sorted(set().union(*edges))
    base, *rest = edges
    diff = [[int(v in e) - int(v in base) for v in vertices] for e in rest]
    r = rank(diff)
    return all(rank([[a for v, a in zip(vertices, row) if v not in e] for row in diff]) == r
               for e in edges)


def partitions(m, lo=1):
    if not m:
        yield ()
    for i in range(lo, m + 1):
        for q in partitions(m - i, i):
            yield (i, *q)


def search(m):
    raw = candidates = 0
    for donor in partitions(m):
        mult = Counter(donor)
        types = tuple(mult)
        layers = defaultdict(list)
        for j in range(1, len(types) + 1):
            for e in combinations(types, j):
                w = Q(prod(mult[x] for x in e), capacity(e, m))
                layers[sum(e)].append((e, w))
        for t, rows in layers.items():
            full = sum(x for _, x in rows)
            if full <= 1:
                continue
            raw += 1
            rows.sort(key=lambda ew: ew[1])
            work = [(0, full, ())]
            while work:
                i, total, deleted = work.pop()
                if i == len(rows):
                    candidates += 1
                    es = [frozenset(e) for j, (e, _) in enumerate(rows) if j not in deleted]
                    if liftable(es):
                        print("LIFTABLE", m, donor, t, total, es, flush=True)
                        return raw, candidates, True
                    continue
                work.append((i + 1, total, deleted))
                if total - rows[i][1] > 1:
                    work.append((i + 1, total - rows[i][1], (*deleted, i)))
    return raw, candidates, False


def main():
    p = argparse.ArgumentParser()
    p.add_argument("sizes", nargs="*", type=int, default=[26, 30, 34])
    for m in p.parse_args().sizes:
        print("capacity / raw-overbudget layers / overweight subfamilies / generic violation:",
              m, *search(m), flush=True)


if __name__ == "__main__":
    main()
