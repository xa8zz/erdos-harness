"""Check the nested fragmentation identity and shared-clock renewal ceilings."""

from math import log
from random import Random


def check_tree(n, rng):
    events = []
    cost = 0
    entropy = 0
    st = [n]
    per_cap = [0] * n
    while st:
        m = st.pop()
        if m == 1:
            continue
        d = rng.randrange(2, min(m, 6) + 1)
        breaks = [0, *sorted(rng.sample(range(1, m), d - 1)), m]
        cost += (d - 1) * m
        events.append((m, d - 1))
        for lo, hi in zip(breaks, breaks[1:]):
            s = hi - lo
            st.append(s)
            entropy += s * log(m / s)
            for c in range(s, m):
                per_cap[c] += 1
    assert sum(per_cap) == cost
    assert abs(entropy - n * log(n)) < 1e-8
    assert cost >= entropy / log(2) - 1e-8
    per_cap.append(1)
    for j in range(4):
        a, b = sorted(rng.sample(range(1, n + 1), 2))
        x = sum(per_cap[a:b])
        assert x == b * per_cap[b] - a * per_cap[a] + sum(m * e for m, e in events if a < m <= b)


def price(b, k, n=1 << 15):
    def f(j):
        t = (j / n) ** (1 / b)
        v = .5 - k * t / 4
        return v * (v / (1 + t)) ** b / b
    mid = sum(f(j) for j in range(1, n)) / n
    return mid + f(n) / n, mid + f(0) / n


if __name__ == "__main__":
    rng = Random(872)
    for n in [2, 4, 8, 13, 37, 128]:
        for _ in range(100):
            check_tree(n, rng)
    print("600 nested trees; full entropy and 2400 subinterval identities passed")
    for b in [.30845, .30852]:
        print("monotone Darboux sums (floating, not interval arithmetic)", b, price(b, 1 / log(2)))
    assert price(.30845, 1 / log(2))[0] > 1 > price(.30852, 1 / log(2))[1]
