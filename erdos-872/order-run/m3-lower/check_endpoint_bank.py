from fractions import Fraction as F
from itertools import combinations, product


def lattice_lifts():
    cases = 0
    for offset in (F(0), F(1, 7), F(4, 5)):
        for unit in (F(1, 4), F(1, 13)):
            for total in range(17, 41):
                x = (total + offset) * unit
                for target in range(2, total // 2):
                    t = target * unit
                    for foreign in range(total - 2, total + 1):
                        v = x - foreign * unit
                        for majority in range(total // 2 + 1, total - target):
                            w = x - t - majority * unit
                            pad = foreign - target - majority
                            if pad <= 0:
                                continue
                            assert w - v == pad * unit
                            assert x - (target + majority + pad) * unit == v
                            cases += 1
    return cases


def mixed_rows():
    cases = 0
    for m, width in product(range(2, 10), range(1, 6)):
        ids = tuple(range(m))
        cells = [ids[i:i + width] for i in range(0, m, width)]
        all_holes = list(product(*cells))
        worst = F(len(cells), m)
        assert worst <= F(1, width) + F(1, m)
        for h in range(4):
            paid = sum(all_holes[h % len(all_holes)].count(i) for i in ids)
            assert F(paid, m) == worst
            for incurred in combinations(ids, min(m, h)):
                gross = sum((F(7) for _ in ids), F())
                old = sum((F(13) for _ in incurred), F())
                assert gross - old - 7 * paid >= (1 - worst) * gross - old
                cases += 1
        if width > 1 and len(cells[0]) > 1:
            victim = all_holes[0][0]
            assert F(all_holes[0].count(victim), 1) == 1 > worst
    return cases


def capped_requests():
    cases = 0
    for m in range(1, 10):
        for flags in product((0, 1), repeat=m):
            for cap in (F(1, 5), F(1), F(7, 5)):
                eps = F(1, 3)
                right = F(1)
                count = 0
                product_of_prices = F(1)
                for i in reversed(flags):
                    count += i
                    left = 1 + min(cap, eps * count)
                    f = left / right
                    assert 1 <= f <= 1 + eps * i
                    assert 0 <= (f - 1) * right <= eps * i
                    product_of_prices *= f
                    right = left
                assert product_of_prices == 1 + min(cap, eps * sum(flags))
                cases += 1
    return cases


def signed_cuts():
    cases = 0
    for w, d in product(range(1, 8), range(15)):
        for chi, beta, scale in product(
            (F(9, 10), F(19, 20)), (F(1, 2), F(2, 3), F(8, 9)), (F(1, 4), F(1, 2), F(1))
        ):
            before = beta * w - d
            assert w - d - before == (1 - beta) * w
            assert -before >= -beta * w
            assert w - d - (1 - chi) * w == chi * w - d
            assert max(F(), chi * w - d) >= scale * (chi * w - d)
            cases += 1
    return cases


if __name__ == "__main__":
    print("synchronized lattice lifts", lattice_lifts())
    print("whole-bin mixed endpoint and signed debits", mixed_rows())
    print("bounded backward premium identities", capped_requests())
    print("positive/senior, ambient, and whole-child scalar cuts", signed_cuts())
