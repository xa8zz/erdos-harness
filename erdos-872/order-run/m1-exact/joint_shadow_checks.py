"""Finite two-/three-axis joint-potential and unique-shadow checks."""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

from affine_packets import system


def packets(q, k):
    return [h for _, _, hs in system(q, [k], 872) for h in hs]


def sample_edges(axes, cap=None):
    out = []
    for pp in product(*axes):
        if cap is not None and len(out) >= cap:
            break
        prow = [((-1, j),) + tuple((x, 0) for x in h)
                for (j, h) in pp]
        verts = [t for t in product(*prow) if any(x == -1 for x, _ in t)]
        assert len(verts) == len(set(verts))
        corners = [tuple(c) for c in product(*(h for _, h in pp))]
        out.append((verts, corners))
    return out


def structural(q, ks):
    axes = [list(enumerate(packets(q, k))) for k in ks]
    edges = sample_edges(axes)
    degrees, codeg = Counter(), Counter()
    for verts, _ in edges:
        degrees.update(verts)
        codeg.update(tuple(sorted(pair)) for pair in combinations(verts, 2))
    def dim(v):
        return sum(x == -1 for x, _ in v)
    # Here every label has at most q+1 incident packets in the sole channel.
    env = {v: (q+1)**(len(ks)-dim(v)) for v in degrees}
    for v, d in degrees.items():
        assert d <= env[v]
    for (u, v), val in codeg.items():
        assert val * (q+1) <= max(env[u], env[v])
    for j, aa in enumerate(axes):
        pair_owner = {}
        for i, h in aa:
            for ab in combinations(sorted(h), 2):
                assert ab not in pair_owner
                pair_owner[ab] = i
        for verts, _ in edges:
            ids = {v[j][1] for v in verts if v[j][0] == -1}
            assert len(ids) == 1
            i, = ids
            for ab in combinations(sorted(aa[i][1]), 2):
                assert pair_owner[ab] == i
    return len(edges), len(degrees), len(codeg), max(codeg.values())


def stopped_replay():
    rng = Random(872)
    axes = [list(enumerate(packets(3, 2)))] * 2
    edges = sample_edges(axes)
    h = len(edges[0][0])
    verts = sorted({v for ed, _ in edges for v in ed})
    ids = {v: j for j, v in enumerate(verts)}
    edgeids = [{ids[v] for v in e} for e, _ in edges]
    corners = [set(c) for _, c in edges]
    singles = sorted(set.union(*corners))
    allowed = [set(singles)] + [
        {s for s in singles if rng.random() < rho}
        for rho in (.9, .8, .7, .65, .6, .55, .5, .45)]
    tests = [{e for e, c in enumerate(corners) if c <= w} for w in allowed]
    blocked, claimed = set(), set()
    left = set(range(len(verts)))
    active = set(range(len(tests)))
    checks = elim = 0
    while len(left) >= 2 and active:
        weights = {e: (0 if blocked & v else 2**len(v & claimed))
                   for e, v in enumerate(edgeids)}
        values = {t: sum(weights[e] for e in tests[t]) for t in active}
        gain = {t: defaultdict(int) for t in active}
        for t in active:
            for e in tests[t]:
                for v in left & edgeids[e]:
                    gain[t][v] += weights[e]
        wts = {t: 1 + rng.randrange(128) for t in active}
        def score(v):
            return sum(wts[t]*gain[t][v] for t in active)
        u = max(sorted(left), key=score)
        if score(u) == 0:
            break
        left.remove(u)
        claimed.add(u)
        v = (max(sorted(left), key=score) if checks % 3
             else rng.choice(sorted(left)))
        assert score(u) >= score(v)
        left.remove(v)
        blocked.add(v)
        if checks in (7, 41):
            hole = rng.choice(singles)
            dropped = {t for t in active if hole in allowed[t]}
            active -= dropped
            elim += len(dropped)
        for t in active:
            new = sum(2**len(edgeids[e] & claimed) for e in tests[t]
                      if not edgeids[e] & blocked)
            overlap = sum(weights[e] for e in tests[t]
                          if u in edgeids[e] and v in edgeids[e])
            assert new == values[t] + gain[t][u] - gain[t][v] - overlap
            assert overlap <= (1 << h) * sum(
                u in edgeids[e] and v in edgeids[e] for e in tests[t])
        checks += 1
    assert checks > 7 and elim > 0
    return checks, elim, len(active)


if __name__ == "__main__":
    for q, ks in [(3, (2, 2)), (5, (2, 3)), (3, (2, 2, 2))]:
        print("q, packet sizes, edges/vertices/distinct codegrees/max:",
              q, ks, *structural(q, ks))
    print("integer stopped-pair transitions, pruned and surviving tests:",
          *stopped_replay())
