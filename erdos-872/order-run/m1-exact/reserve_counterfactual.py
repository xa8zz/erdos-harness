"""Conditional debt-law roots only: no reserve-to-debt theorem is presumed."""


def root(price):
    lo, hi = .1, .49
    for _ in range(27):
        b = (lo + hi) / 2
        if price(b) > 1:
            lo = b
        else:
            hi = b
    return (lo + hi) / 2


def scalar(b, k, m=8192):
    tot = 0
    for j in range(m):
        t = ((j + .5) / m) ** (1 / b)
        v = .5 - k * t / 4
        tot += v * (v / (1 + t)) ** b
    return tot / (m * b)


def overlap(b, k, top, n=42, m=512):
    mat = [[0.0] * (n + 1) for _ in range(n + 1)]
    step = top**b / m
    for i, row in enumerate(mat):
        u = i / (2 * n)
        for j in range(m):
            t = ((j + .5) * step) ** (1 / b)
            v = .5 - k * t / (4 * (1 + t * u))
            if v <= 0:
                continue
            dst = max(0, min(n, 2 * n * v * (1 + t * u) / (1 + t)))
            l = int(dst)
            wt = v * (v / (1 + t)) ** b * step / b
            row[l] += (1 - (dst - l)) * wt
            if l < n:
                row[l + 1] += (dst - l) * wt
    h = [1.0] * (n + 1)
    for _ in range(20):
        y = [sum(v * u for v, u in zip(row, h)) for row in mat]
        h = [v / y[0] for v in y]
    return y[0]


if __name__ == "__main__":
    for name, price in [
        ("old ideal K=1,T=1", lambda b: scalar(b, 1)),
        ("overlap actual K=13/8,T=6/5", lambda b: overlap(b, 13/8, 6/5)),
        ("overlap ideal K=1,T=6/5", lambda b: overlap(b, 1, 6/5)),
        ("overlap ideal K=1,T=2", lambda b: overlap(b, 1, 2)),
    ]:
        b = root(price)
        print(name, f"gain {b:.8f}, exponent {1-b:.8f}")
