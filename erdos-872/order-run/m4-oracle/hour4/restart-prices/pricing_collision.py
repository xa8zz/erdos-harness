#!/usr/bin/env python3
"""Real squarefree endpoint histories with indistinguishable first/pair star prices."""

from functools import cache
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import json


def prime(x):
    return x > 2 and x % 2 != 0 and all(x % d for d in range(3, isqrt(x) + 1, 2))


def primes(lo, hi):
    return (p for p in range(max(3, lo) | 1, hi + 1, 2) if prime(p))


def live(history, x):
    return all(y % x and x % y for _, y in history)


def factor_matchings(pivots):
    return tuple(
        frozenset(
            tuple(sorted((pivots[i], pivots[j])))
            for i, j in [(5, k), ((k + 1) % 5, (k - 1) % 5), ((k + 2) % 5, (k - 2) % 5)]
        )
        for k in range(5)
    )


def certificate(pivots, donors, roots, cap, common_triples, graphs=None):
    root = prod(roots)
    tops = tuple(prod(q for q in roots if q != r) for r in roots)
    labels = frozenset(pivots + donors + roots)
    n = root * cap
    pairs = tuple(combinations(pivots, 2))
    covers = {p: root * p for p in pivots}
    targets = {(p, d): (*roots, p, d) for p, d in product(pivots, donors)}
    pair_faces = {(i, e): tuple(r for j, r in enumerate(roots) if i != j) + e
                  for i, e in product(range(3), pairs)}
    triples = tuple(combinations(pivots + donors, 3)) if common_triples else ()
    proper_guards = {
        prod(z for z in fs if z != q)
        for fs in pair_faces.values()
        for q in fs
    } | {
        prod(z for z in fs if z != q)
        for (p, d), fs in targets.items()
        for q in fs
        if q != d
    } | {prod(e) for t in triples for e in combinations(t, 2)}
    proper_guards = sorted(v for v in proper_guards if not any(w != v and w % v == 0 for w in proper_guards))
    assert not any(v % b == 0 for v in proper_guards for b in covers.values())
    assert not any(v % prod(fs) == 0 for v in proper_guards for fs in pair_faces.values())
    assert not any(v % prod(t) == 0 for v in proper_guards for t in triples)
    guards = []
    for v in proper_guards:
        lo, hi = n // (2 * v) + 1, n // v
        tag = next((p for p in primes(lo, hi) if p not in labels), None)
        assert tag is not None, (v, lo, hi)
        guards.append(v * tag)
    assert all(n // 2 < x <= n for x in guards) and len(guards) == len(set(guards))
    assert all(prime(p) for p in labels)

    neutral = primes(n // 2 + 1, n)
    prefix = []
    for guard in guards:
        q = next(neutral)
        while q in guards:
            q = next(neutral)
        prefix.extend((("P", guard), ("S", q)))
    for t in triples:
        q = next(neutral)
        while q in guards:
            q = next(neutral)
        prefix.extend((("P", q), ("S", prod(t))))
    if graphs is None:
        factors = factor_matchings(pivots)
        assert len(set.union(*(set(f) for f in factors))) == 15
        assert all(len(set(p for e in f for p in e)) == 6 for f in factors)
        masks = []
        for parity in (0, 1):
            patterns = tuple(bits for bits in product((0, 1), repeat=3) if sum(bits) % 2 == parity) + ((0, 1, 1),)
            masks.append({e: bits for f, bits in zip(factors, patterns) for e in f})
        order = 2
    else:
        masks = [{e: (1, 1, 1) if e in g else (0, 0, 0) for e in pairs} for g in graphs]
        order = 3
    attacks = [[pair_faces[i, e] for e in pairs for i in range(3) if not mask[e][i]] for mask in masks]
    assert len(attacks[0]) == len(attacks[1])
    remaining_neutral = []
    for _ in attacks[0]:
        q = next(neutral)
        while q in guards:
            q = next(neutral)
        remaining_neutral.append(q)
    histories = []
    ledgers = []
    signatures = []
    closures = []
    for mask, seeds in zip(masks, attacks):
        history = prefix + [move for q, attack in zip(remaining_neutral, seeds) for move in (("P", q), ("S", prod(attack)))]
        s_factors = {prod(t): t for t in (*triples, *seeds)}
        for k, (role, move) in enumerate(history):
            assert role == "PS"[k % 2] and 1 < move <= n and live(history[:k], move), (k, role, move)
            if role == "P":
                assert move > n // 2
            if role == "S" and move in s_factors:
                fs = s_factors[move]
                assert all(not live(history[:k], move // p) for p in fs)
                assert all(any(x % prod(f) == 0 for r, x in history[:k] if r == "P")
                           for sz in range(1, len(fs)) for f in combinations(fs, sz))
            elif role == "S":
                assert prime(move)

        for (p, d), fs in targets.items():
            v = prod(fs)
            assert v <= n and live(history, v), (p, d, v)
            proper = {prod(k) for sz in range(1, len(fs)) for k in combinations(fs, sz)}
            assert {x for x in proper if live(history, x)} == {covers[p]}
        assert all(not live(history, root // q) for q in roots)
        assert not live(history, root)
        assert all(live(history, v) and all(not live(history, v // q) for q in roots + (p,))
                   for p, v in covers.items())
        for i, e in pair_faces:
            assert live(history, tops[i] * prod(e)) == bool(mask[e][i])
        joint = {e for e in pairs if live(history, root * prod(e))}
        assert joint == {e for e in pairs if all(mask[e])}
        assert all(root * prod(e) <= n for e in pairs)
        for tiny in combinations(pivots + donors, 3):
            if root * prod(tiny) <= n:
                assert common_triples and not live(history, root * prod(tiny))
        signatures.append({
            (p, selected, bits): sum(
                tuple(mask[e][i] for i in selected) == bits for e in pairs if p in e
            )
            for p in pivots
            for k in range(1, order + 1)
            for selected in combinations(range(3), k)
            for bits in product((0, 1), repeat=k)
        })
        histories.append(history)
        ledgers.append(mask)
        closures.append(joint)
    assert histories[0][:len(prefix)] == histories[1][:len(prefix)]
    assert [x for r, x in histories[0] if r == "P"] == [x for r, x in histories[1] if r == "P"]
    assert signatures[0] == signatures[1]
    if graphs is None:
        assert not closures[0] and closures[1] == set(factors[3])
    else:
        assert closures == list(graphs)
    scores = []
    for joint in closures:
        carr = tuple(sum(1 << pivots.index(p) for p in e) for e in sorted(joint))
        lo, hi = (value(len(pivots), len(donors), carr, mode) for mode in ("lower", "upper"))
        assert lo == hi
        scores.append(lo)
    assert scores == ([6, 7] if graphs is None else [17, 18]), scores
    restriction = None
    if graphs is not None:
        keep = (pivots[0], pivots[4])
        suffix = [move for p in pivots if p not in keep for move in (("P", next(neutral)), ("S", covers[p]))]
        restricted_scores, restricted_edges = [], []
        for history in histories:
            extended = history + suffix
            for k in range(len(history), len(extended)):
                role, x = extended[k]
                assert live(extended[:k], x) and x <= n and role == "PS"[k % 2]
                if role == "P":
                    assert x > n // 2 and prime(x)
                else:
                    assert all(not live(extended[:k], x // q) for q in roots + (x // root,))
            assert {p for p in pivots if live(extended, covers[p])} == set(keep)
            assert all(live(extended, prod(fs)) == (p in keep) for (p, _), fs in targets.items())
            edge = live(extended, root * prod(keep))
            carr = (3,) if edge else ()
            lo, hi = (value(2, len(donors), carr, mode) for mode in ("lower", "upper"))
            assert lo == hi
            restricted_edges.append(edge)
            restricted_scores.append(lo)
        assert restricted_edges == [True, False] and restricted_scores == [5, 3]
        restriction = dict(kept_pivots=keep, common_suffix=suffix, pair_live=restricted_edges,
                           target_values=restricted_scores)
    return dict(N=n, B=2, pivots=pivots, donors=donors, roots=roots, common_prefix_plies=len(prefix),
                branch_plies=len(histories[0]) - len(prefix), guards=len(guards), common_triplet_attacks=len(triples),
                equal_star_moment_order=order,
                groups={p: [prod(v) for (u, d), v in targets.items() if u == p] for p in pivots},
                pair_masks=[{"pair": e, "left": ledgers[0][e], "right": ledgers[1][e]} for e in pairs],
                closure_carriers=[sorted(root * prod(e) for e in supports) for supports in closures],
                target_values=scores, histories=histories, restriction=restriction)


def value(groups, multiplicity, edges, mode):
    @cache
    def run(open_, protected, active, P):
        if not open_:
            return (protected + P) // 2
        live_edges = tuple((i, pair) for i, pair in enumerate(edges) if active >> i & 1 and open_ & pair == pair)
        active = sum(1 << i for i, pair in live_edges)
        open_groups = tuple(1 << i for i in range(groups) if open_ >> i & 1)
        if P:
            values = [1 + run(open_ ^ a, protected + multiplicity - 1, active, False) for a in open_groups]
            values += [run(open_ ^ pair, protected + 2 * multiplicity, active, False) for _, pair in live_edges]
            if protected:
                values.append(1 + run(open_, protected - 1, active, False))
            if mode == "upper":
                values += [run(open_ ^ a, protected + multiplicity, active, False) for a in open_groups]
                values.append(run(open_, protected, active, False))
            return max(values)
        values = [run(open_ ^ a, protected, active, True) for a in open_groups]
        if protected:
            values.append(run(open_, protected - 1, active, True))
        if mode == "lower":
            values.append(run(open_, protected, active, True))
            values += [run(open_, protected, active ^ (1 << i), True) for i, _ in live_edges]
        return min(values)
    return run((1 << groups) - 1, 0, (1 << len(edges)) - 1, True)


def check_three_moments():
    patterns = tuple(product((0, 1), repeat=3))

    def allocations(total, slots):
        if slots == 1:
            yield (total,)
        else:
            for x in range(total + 1):
                for rest in allocations(total - x, slots - 1):
                    yield (x, *rest)

    tests = 0
    for w in range(9):
        minimum = {}
        for masses in allocations(w, len(patterns)):
            first = tuple(sum(m for bits, m in zip(patterns, masses) if bits[i]) for i in range(3))
            pairs = tuple(
                sum(m for bits, m in zip(patterns, masses) if bits[i] and bits[j])
                for i, j in combinations(range(3), 2)
            )
            k = first, pairs
            minimum[k] = min(minimum.get(k, w), masses[0])
            tests += 1
        for (first, pairs), observed in minimum.items():
            assert observed == max(0, w - sum(first) + sum(pairs) - min(pairs))
    return tests


if __name__ == "__main__":
    print("Sharp three-context retention bound checked over", check_three_moments(), "integer atom tables.")
    low = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    ring = lambda vs: {tuple(sorted((x, vs[(i + 1) % len(vs)]))) for i, x in enumerate(vs)}
    choices = [
        ((67, 71, 73, 79, 83, 89), (97, 101, 103), (127, 131, 137), 9167, False),
        ((3, 5, 7, 11, 13, 17), (19, 23, 29), (31, 37, 41), 1247, True),
        (low, (37, 41, 43, 47, 53), (59, 61, 67), 3763, True, (ring(low[:5]) | ring(low[5:]), ring(low))),
    ]
    for ix, choice in enumerate(choices):
        data = certificate(*choice)
        out = Path(__file__).with_name(f"pricing-collision-{ix}.json")
        out.write_text(json.dumps(data, separators=(",", ":")) + "\n")
        print({key: value for key, value in data.items() if key not in ("histories", "pair_masks", "groups")})
