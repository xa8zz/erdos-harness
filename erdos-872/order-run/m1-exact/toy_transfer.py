"""Two players in the SAME terminal-port transfer, plus ideal debt-root checks."""

from math import exp, log


def root(f, lo=1e-5, hi=2.0):
    assert f(lo) > 1 > f(hi)
    for _ in range(65):
        m = (lo + hi) / 2
        if f(m) > 1:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def ideal_debt(b, cap):
    q = cap / (1 + cap)
    return 2 ** (-1 - b) * sum(q ** (b + j) / (b + j) for j in range(500))


def compare(xs, ys):
    return xs % ys == 0 or ys % xs == 0


def local(board, weight):
    if not board:
        return (0.0, 0.0)
    cs = [(weight(x), local(tuple(y for y in board if not compare(x, y)), weight)) for x in board]
    return max(w + b for w, (_, b) in cs), min(w + a for w, (a, _) in cs)


BOARDS = ((2, 3, 6, 10, 15), (2, 3, 4, 6, 8, 9, 12))


def operator(b, h):
    return tuple(local(board, lambda x: exp(-b * log(x)) * h[x % 2])[k] for k, board in enumerate(BOARDS))


def spectral(b):
    h = (1.0, 1.0)
    for _ in range(300):
        y = operator(b, h)
        ratios = [v / w for v, w in zip(y, h)]
        if max(ratios) - min(ratios) < 1e-12:
            return sum(ratios) / 2, h, min(ratios), max(ratios)
        h = tuple((v / y[0] + w) / 2 for v, w in zip(y, h))
    raise AssertionError((b, h, ratios))


if __name__ == "__main__":
    for a in [.10, .25, .5, 8 / 11, 1, 2, 4]:
        b = root(lambda b: ideal_debt(b, a))
        print(f"ideal debt cap {a:.9f}, b = {b:.12f}, alpha = {1-b:.12f}")
    print("unpriced half-draft B=4", root(lambda b: .5 / (b * 4 ** b)))
    b = root(lambda b: spectral(b)[0])
    print("finite branching port toy ONLY:", f"b={b:.12f}", spectral(b))
