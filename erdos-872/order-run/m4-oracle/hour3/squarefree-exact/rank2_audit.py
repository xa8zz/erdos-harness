"""Independent rank-two DP: only atom counts, leaf edges and orphan units."""

import argparse
from functools import cache
from itertools import combinations_with_replacement
from math import prod

from check import faces, partition


def analyze(n, b):
    board, primes = faces(n, b)
    if any(len(z) > 2 for z in board.values()):
        raise ValueError("Rank exceeds two")
    active, isolated = partition(board)
    atoms = [p for p in active if len(board[p]) == 1]
    nbr = {p: {q for q in atoms if q != p and p * q <= n} for p in atoms}
    groups = []
    for p in atoms:
        for block in groups:
            q = block[0]
            if nbr[p] - {q} == nbr[q] - {p}:
                block.append(p)
                break
        else:
            groups.append([p])
    link = [[(g[0] * h[0] <= n if i != j else len(g) > 1 and g[0] * g[1] <= n)
             for j, h in enumerate(groups)] for i, g in enumerate(groups)]
    for i, g in enumerate(groups):
        for j, h in enumerate(groups):
            assert all((p * q <= n) == link[i][j] for p in g for q in h if p != q)
    edges = [(i, j) for i, j in combinations_with_replacement(range(len(groups)), 2) if link[i][j]]
    adj = [[j for j, e in enumerate(row) if e] for row in link]
    starts = tuple(map(len, groups))
    none = (0,) * len(starts)

    def change(state, i, delta):
        return state[:i] + (state[i] + delta,) + state[i + 1 :]

    def ev(a, c, r, s):
        isolated_now = tuple(
            not a[i] or sum(a[j] + c[j] for j in adj[i]) == int(link[i][i])
            for i in range(len(a))
        )
        if any(a[i] and isolated_now[i] for i in range(len(a))):
            r += sum(a[i] for i in range(len(a)) if isolated_now[i])
            a = tuple(0 if isolated_now[i] else q for i, q in enumerate(a))
        if not any(a):
            return (r + (not s)) // 2
        c = tuple(q if q and any(a[j] for j in adj[i]) else 0 for i, q in enumerate(c))
        return r // 2 + solve(a, c, r % 2, s)

    @cache
    def solve(a, c, r, s):
        options = [ev(a, c, r - 1, not s) + (not s)] if r else []
        for i, q in enumerate(a):
            if not q:
                continue
            left = change(a, i, -1)
            if s:
                options.append(ev(left, c, r, False))
            else:
                live_leaves = sum(c[j] for j in adj[i])
                if live_leaves:
                    options.append(2 + ev(left, change(c, i, 1), r + live_leaves - 1, True))
        if not s:
            for i, j in edges:
                if a[i] and a[j] > (i == j):
                    left = change(change(a, i, -1), j, -1)
                    picked = change(change(c, i, 1), j, 1)
                    orphan = sum(c[p] for p in adj[i]) + sum(c[p] for p in adj[j])
                    options.append(3 + ev(left, picked, r + orphan, True))
        return (min if s else max)(options)

    r = len(isolated)
    p, s = (ev(starts, none, r, who) for who in (False, True))
    p_open = dict.fromkeys(isolated, 1 + ev(starts, none, r - 1, True)) if isolated else {}
    for i, j in edges:
        a = change(change(starts, i, -1), j, -1)
        c = change(change(none, i, 1), j, 1)
        val = 3 + ev(a, c, r, True)
        p_open.update({x * y: val for x in groups[i] for y in groups[j] if x != y})
    optimal = sorted(v for v, score in p_open.items() if score == p)
    init = []
    for q in primes:
        if prod(init) * q > n:
            break
        init.append(q)
    primorial = prod(init)
    assert not p_open or max(p_open.values()) == p
    return p, s, optimal, primorial, p_open.get(primorial), solve.cache_info().currsize


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("n", type=int)
    p.add_argument("b", type=int)
    args = p.parse_args()
    p_score, s_score, opts, primorial, initial, states = analyze(args.n, args.b)
    print(args.n, args.b, p_score, s_score, "P optima", opts,
          f"primorial {primorial} scores {initial}; {states} states")
