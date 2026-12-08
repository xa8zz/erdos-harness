"""Checks the rank potential, adversarial disjoint covers and triple-facet gluing."""

from itertools import combinations, product
from random import Random


def coords(mask):
    while mask:
        a = mask & -mask
        yield a
        mask ^= a


def cells(box):
    return set(product(*(coords(s) for s in box)))


def weight(box):
    return 1 << sum(s.bit_count() > 1 for s in box)


def carve(box, cell):
    children = []
    for i, (s, x) in enumerate(zip(box, cell)):
        if s != x:
            children.append((*cell[:i], s ^ x, *box[i + 1:]))
    return children


def solve(boxes, holes, policy):
    todo = list(boxes)
    won, lost = [], set()
    def insert(cell):
        for i, box in enumerate(todo):
            if all(x & s for x, s in zip(cell, box)):
                todo.pop(i)
                todo.extend(carve(box, cell))
                lost.add(cell)
                break
    for h in holes:
        insert(h)
    initial = sum(map(weight, todo))
    while todo:
        prev = sum(map(weight, todo))
        h = policy(todo)
        if h is not None:
            insert(h)
        if todo:
            j = max(range(len(todo)), key=lambda i: weight(todo[i]))
            won.append(todo.pop(j))
        assert sum(map(weight, todo)) < prev
    assert len(won) <= initial
    return won, lost


def checks():
    rng = Random(91912)
    shapes = games = 0
    for r in range(1, 6):
        for ns in product(range(1, 5), repeat=r):
            box = tuple((1 << n) - 1 for n in ns)
            x = tuple(1 << rng.randrange(n) for n in ns)
            a = carve(box, x)
            assert sum(map(weight, a)) - max(map(weight, a), default=0) < weight(box)
            area = cells(box) - {x}
            union = set()
            for child in a:
                other = cells(child)
                assert not union & other
                union |= other
            assert union == area
            shapes += 1
        for _ in range(30):
            box = tuple((1 << rng.randrange(2, 5)) - 1 for j in range(r))
            orig = cells(box)
            holes = rng.sample(sorted(orig), min(len(orig), rng.randrange(1, 11)))
            won, lost = solve([box], holes, lambda curr: rng.choice(sorted(cells(max(curr, key=weight)))))
            union = set(lost)
            for child in won:
                assert not cells(child) & union
                union |= cells(child)
            assert union == orig and len(won) <= (1 << r) * (len(holes) + 1)
            games += 1
    joins = 0
    axes = (7, 15, 7)
    for _ in range(150):
        covers = {}
        for i, j in combinations(range(3), 2):
            box = axes[i], axes[j]
            holes = rng.sample(sorted(cells(box)), rng.randrange(1, 6))
            covers[i, j] = solve([box], holes, lambda curr: None)[0]
        refined = []
        for xy, xz, yz in product(covers[0, 1], covers[0, 2], covers[1, 2]):
            b = (xy[0] & xz[0], xy[1] & yz[0], xz[1] & yz[1])
            if all(b):
                refined.append(b)
        good = {c for c in cells(axes) if all(any((c[i], c[j]) in cells(b) for b in cover)
                                               for (i, j), cover in covers.items())}
        assert sum(len(cells(b)) for b in refined) == len(good)
        assert set().union(*(cells(b) for b in refined)) == good
        joins += 1
    for _ in range(160):
        n = rng.randrange(3, 14)
        u = [[rng.randrange(10) for _ in range(n)] for _ in range(n)]
        lhs = sum(u[i][j] * u[i][k] * u[j][k] for i, j, k in product(range(n), repeat=3))
        rhs = sum(x*x for row in u for x in row)
        assert lhs * lhs <= rhs**3
    print("rank-potential shapes:", shapes, "dynamic games:", games, "disjoint facet joins:", joins,
          "integral triangle inequalities:", 160)


if __name__ == "__main__":
    checks()
