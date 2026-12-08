from fractions import Fraction as F
from itertools import product
from math import prod


def gate_checks():
    count = 0
    for beta, w, debt, x in product(
        [F(i, 7) for i in range(1, 7)], range(1, 8), range(11), [0, 1]
    ):
        pending = beta * w - debt
        settled = x * (w - debt)
        assert settled - pending >= (x - beta) * w
        if x:
            assert (x - beta) * w == settled - pending
        count += 1
    return count


def endpoint_checks():
    count = 0
    for ranks in product((1, 2, 3), repeat=3):
        for choices in product((0, 1, 2), repeat=3):
            u = [F(j + 1, 24) for j in choices]
            t = [max(F(1, 2**r), 2 * uu) for r, uu in zip(ranks, u)]
            g = [F(5 + j, 8) for j in choices]
            a = prod(u)
            b = [2**r * uu / gg for r, uu, gg in zip(ranks, u, g)]
            raw = sum((2**r - 1) * 2**sum(ranks[j+1:]) * a
                      / (tt * prod(u[:j])) for j, (r, tt) in enumerate(zip(ranks, t)))
            td = sum((2**r - 1) * u[j] * prod(b[j+1:]) / (t[j] * g[j])
                     for j, r in enumerate(ranks))
            assert raw <= td
            for boost in (F(1), F(5, 4), F(719, 27)):
                wg = F(1, 8) * prod(g)
                main = wg * boost * F(3, 4) * F(9, 10)
                for j in range(3):
                    price = F(1, 8) * prod(g[j+1:]) * boost
                    assert price / main == 1 / (prod(g[:j+1]) * F(3, 4) * F(9, 10))
            count += 1
    return count


if __name__ == "__main__":
    print("signed transition branches", gate_checks())
    print("whole-endpoint/cancellation cases", endpoint_checks())
