from collections import Counter
from itertools import combinations, product
from math import lcm


def complete_states():
    checked = 0
    for n in range(1, 6):
        vertices = set(range(n))
        edges = list(combinations(range(n), 2))
        for weights in product(range(1, 4), repeat=n):
            def potential(v, blocked):
                return 2 * sum(weights[i] for i in v) - sum(
                    min(weights[i], weights[j]) for i, j in blocked
                )

            for mask in range(1 << len(edges)):
                blocked = {e for i, e in enumerate(edges) if mask >> i & 1}
                i = max(vertices, key=lambda q: weights[q])
                neighbors = [
                    j for j in vertices - {i}
                    if tuple(sorted((i, j))) not in blocked
                ]
                opened = {i}
                if neighbors:
                    opened.add(max(neighbors, key=lambda q: weights[q]))
                remaining = vertices - opened
                reduced = {e for e in blocked if set(e) <= remaining}
                before = potential(vertices, blocked)
                gained = 3 * sum(weights[j] for j in opened)
                assert gained + potential(remaining, reduced) >= before
                for j in remaining:
                    after = potential(remaining - {j}, {e for e in reduced if j not in e})
                    assert gained + after >= before
                for e in combinations(sorted(remaining), 2):
                    assert gained + potential(remaining, reduced | {e}) >= before
                checked += 1
    return checked


def matching_states():
    checked = 0
    for n in range(1, 9):
        vertices = set(range(n))
        for pair_count in range(n // 2 + 1):
            pairs = {(2 * i, 2 * i + 1) for i in range(pair_count)}
            singles = vertices - {i for e in pairs for i in e}
            for weights in product(range(1, 4), repeat=n):
                def potential(v, intact):
                    return 2 * sum(weights[i] for i in v) + sum(
                        min(weights[i], weights[j]) for i, j in intact
                    )

                components = [
                    (2 * max(weights[i], weights[j]) + min(weights[i], weights[j]), (i, j))
                    for i, j in pairs
                ] + [(2 * weights[i], (i,)) for i in singles]
                _, opened = max(components)
                remaining = vertices - set(opened)
                intact = {e for e in pairs if set(e) <= remaining}
                before = potential(vertices, pairs)
                gained = 4 * sum(weights[i] for i in opened)
                assert gained + potential(remaining, intact) >= before
                for j in remaining:
                    after = potential(remaining - {j}, {e for e in intact if j not in e})
                    assert gained + after >= before
                for e in intact:
                    assert gained + potential(remaining, intact - {e}) >= before
                checked += 1
    return checked


def legal(move, history):
    return all(move % prior and prior % move for prior in history)


def proper_divisors(target):
    return {d for d in range(2, target) if target % d == 0}


def check_entry(n, history, targets):
    assert len(history) % 2 == 0
    assert all(2 <= x <= n for x in history)
    assert all(legal(x, history[:i]) for i, x in enumerate(history))
    assert all(n // 2 < t <= n and legal(t, history) for t in targets)


def exclude_second_score(n, history, targets, blockers):
    check_entry(n, history, targets)
    assert all(legal(b, history) for b in blockers)
    tally = Counter()
    for move in range(2, n + 1):
        if not legal(move, history):
            continue
        next_history = (*history, move)
        live = [t for t in targets if legal(t, next_history)]
        if len(live) + (move in targets) < 2:
            tally["already_lost"] += 1
            continue
        reply = next((
            b for b in blockers
            if legal(b, next_history) and any(b in proper_divisors(t) for t in live)
        ), None)
        assert reply is not None, (n, history, targets, move)
        assert 2 <= reply <= n and reply not in targets
        tally[reply] += 1
    return dict(tally)


def actual_boards():
    targets = (154, 182)
    active_history = (42, 231, 273, 25)
    check_entry(300, active_history, targets)
    assert {d for d in proper_divisors(154) if legal(d, active_history)} == {22}
    assert {d for d in proper_divisors(182) if legal(d, active_history)} == {26}
    pair = lcm(22, 26)
    assert pair == 286 and legal(pair, active_history)
    assert all(legal(t, (*active_history, pair)) for t in targets)
    assert all(
        not legal(d, (*active_history, pair))
        for t in targets for d in proper_divisors(t)
    )

    edge_history = (42, 231, 273, 143)
    assert lcm(22, 26) % 143 == 0
    edge_tally = exclude_second_score(300, edge_history, targets, (22, 26))

    guard_history = (26, 18, 50, 225)
    assert lcm(14, 22) == 154 and legal(154, guard_history)
    assert all(not legal(d, guard_history) for d in proper_divisors(30))
    assert lcm(14, 22, 30) == 2310 > 330
    guard_tally = exclude_second_score(330, guard_history, (210, 330), (14, 22, 30))
    return edge_tally, guard_tally


if __name__ == "__main__":
    print(f"Complete-compatibility weighted states: {complete_states():,}")
    print(f"Matching weighted states, including singletons: {matching_states():,}")
    edge, guard = actual_boards()
    print("n=300 usable pair: both targets necessarily score")
    print(f"n=300 composite edge blocker: {sum(edge.values())} first moves, value 1; {edge}")
    print(f"n=330 unguarded lower composite: {sum(guard.values())} first moves, value 1; {guard}")
