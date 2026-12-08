from fractions import Fraction as F
from itertools import product


def main():
    # Complete four-partite donor stock; one high and three low
    # vertices in each edge, two actual labels per slot type.
    # This is an abstract local finite incidence diagnostic, not
    # a substitute for the physical integer packet/guard proof.
    B, Q = 2, 4
    beta = F(B, B + 1)
    tau, gap, delta = F(1), F(1, 10), F(1, 10)
    q = beta * tau
    cut = (1 - gap / 2) * q
    weights = [F(6, 5)] * 2 + [F(4, 5)] * 6
    high = {0, 1}
    edges = [tuple(2 * t + i for t, i in enumerate(choice))
             for choice in product(range(2), repeat=Q)]
    assert sum(weights[x] for x in edges[0] if x not in high) >= (1 + delta) * B * tau
    degree = {v: sum(v in e for e in edges) for v in range(8)}
    D = max(degree.values())
    lam = min(gap * q / 4, delta * q / (4 * Q)) / D

    def surviving(state):
        return [e for e in edges
                if all(state[v] != 2 and (v in high or state[v] != 1) for v in e)]

    def phi(state):
        return sum((F(1, 2 ** sum(v in high and state[v] == 0 for v in e))
                    for e in surviving(state)), F(0))

    def change(state, vs, value):
        out = list(state)
        for v in vs:
            assert out[v] == 0
            out[v] = value
        return tuple(out)

    def priority(state, v):
        assert state[v] == 0
        return beta * weights[v] + lam * (phi(state) - phi(change(state, [v], 2)))

    def codegree(v, w):
        return sum(v in e and w in e for e in edges)

    active = high_moves = bursts = fallbacks = next_hits = 0
    for state in product(range(3), repeat=8):
        live_edges = surviving(state)
        unclaimed = [v for v in range(8) if state[v] == 0]
        if not live_edges or not unclaimed:
            continue
        active += 1
        anchor = max(unclaimed, key=lambda v: priority(state, v))
        K = priority(state, anchor)
        if beta * weights[anchor] > cut:
            high_moves += 1
            box = [v for v in unclaimed if v // 2 == anchor // 2]
            if len(box) < B:
                fallbacks += 1
                box = [anchor]
                allowance = beta * weights[anchor]
            else:
                allowance = F(0)
            updated = change(state, box, 1)
            gain = sum((1 - beta) * weights[v] for v in box) + lam * (phi(updated) - phi(state))
            assert gain + allowance >= K
            for v in unclaimed:
                if updated[v] != 0:
                    continue
                next_hits += 1
                assert priority(updated, v) <= priority(state, v) + lam * sum(
                    codegree(v, w) for w in box if w in high)
        else:
            bursts += 1
            for edge in live_edges:
                assert all(state[v] == 1 for v in edge if v in high)
            box = [v for v in live_edges[0] if v not in high]
            updated = change(state, box, 1)
            gain = sum((1 - beta) * weights[v] for v in box) + lam * (phi(updated) - phi(state))
            assert gain >= K
            for v in unclaimed:
                if updated[v] == 0:
                    next_hits += 1
                    assert priority(updated, v) <= priority(state, v)

    print("exhaustive finite priced-stock states:", active)
    print("high/ordinary branch:", high_moves, "singleton fallbacks:", fallbacks)
    print("low-max burst branch:", bursts, "next-S comparisons:", next_hits)
    print("exact λ:", lam)


if __name__ == "__main__":
    main()
