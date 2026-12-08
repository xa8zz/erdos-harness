"""Exact disjoint-bundle draft and certified upper bank on real divisor layers."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement


def temp(weights):
    return sum((F(w, 1 << j) for j, w in enumerate(sorted(weights, reverse=True), 1)), F())


def bank(cells):
    return sum((sum(c)-temp(c) for c in cells), F())


def norm(cells):
    return tuple(sorted(tuple(sorted(c, reverse=True)) for c in cells if c))


@cache
def box_game(cells, is_short):
    if not cells:
        return 0
    values = []
    for i, c in enumerate(cells):
        rest = cells[:i]+cells[i+1:]
        if is_short:
            for j in range(len(c)):
                values.append(box_game(norm((*rest, c[:j]+c[j+1:])), False))
        else:
            values.append(sum(c)+box_game(rest, True))
    return (min if is_short else max)(values)


def component_boxes(ds, carriers, weights=None):
    ids = {d:d for d in ds}
    def root(d):
        while d != ids[d]:
            ids[d] = ids[ids[d]]
            d = ids[d]
        return d
    for y in carriers:
        captured = [d for d in ds if y > d and y % d == 0]
        if captured:
            r = root(captured[0])
            for d in captured[1:]:
                ids[root(d)] = r
    cells = {}
    for d in ds:
        cells.setdefault(root(d), []).append(d)
    return tuple(tuple(c) for c in cells.values())


def capped(xs):
    return tuple(sorted((b, k) for b, k in xs if b))


@cache
def capped_game(pools, is_short):
    if not pools:
        return 0
    values = []
    for i, (b, k) in enumerate(pools):
        if i and pools[i-1] == pools[i]:
            continue
        for j in range(1, 1+(1 if is_short else min(k, b))):
            rem = capped((*pools[:i], *pools[i+1:], (b-j, k)))
            values.append((0 if is_short else j)+capped_game(rem, not is_short))
    return (min if is_short else max)(values)


def capped_mean(pools):
    value = F()
    for b, k in pools:
        q, r = divmod(b, k+1)
        value += k*q+r-1+F(1, 1 << r)
    return value


def real_three_slot_obstruction():
    n, p, seed = 1000, 37, 851
    slots = [p*q for q in (2, 3, 5)]
    targets = [p*q for q in (14, 21, 25)]
    def live(x, moves):
        return 2 <= x <= n and all(x%y and y%x for y in moves)
    assert seed == p*23 and all(live(x, [seed]) for x in slots+targets)
    for i in range(3):
        other = [j for j in range(3) if i != j]
        y = slots[other[0]]*slots[other[1]]//p
        assert live(y, [seed, slots[i]])
        assert all(not live(slots[j], [seed, slots[i], y]) for j in other)
        assert all(live(targets[j], [seed, slots[i], y]) for j in other)
    f = F(1, 2)*(F(5, 4)+2+F(1, 2))
    assert f == F(15, 8) < capped_mean([(3,2)]) == 2


def layer_test(n, lo, hi):
    ds = tuple(range(lo, hi+1))
    assert hi < 2*lo
    ts = tuple(x for x in range(n//2+1, n+1)
               if sum(x % d == 0 and x != d for d in ds) == 1)
    groups = {d:tuple(x for x in ts if x != d and x % d == 0) for d in ds}
    comp = {x:sum(1 << v for v in range(2, n+1) if x % v == 0 or v % x == 0)
            for x in range(2, n+1)}
    @cache
    def props(live):
        active = [d for d in ds if live >> d & 1]
        available = [y for y in range(2, n+1) if live >> y & 1]
        weights = {d:sum(live >> t & 1 for t in ts_) for d, ts_ in groups.items()}
        cs = component_boxes(active, available, weights)
        fixed = sum(weights[d] for d in ds if d not in active)
        value = fixed + bank(tuple(tuple(weights[d] for d in c) for c in cs))
        if not cs:
            return value, None
        hottest = max(cs, key=lambda c_:temp(weights[d] for d in c_))
        return value, max(hottest, key=weights.get)
    @cache
    def duel(live):
        value, s = props(live)
        if s is None:
            return value
        after = live & ~comp[s]
        end, move = props(after)
        if move is None:
            assert end <= value
            return end
        opts = set(after & ~comp[y] for y in range(2, n+1) if after >> y & 1)
        opts.add(after)
        for l2 in opts:
            assert props(l2)[0] <= value
        return max(duel(l2) for l2 in opts)
    legal = (1 << (n+1))-4
    guaranteed, maximum = props(legal)[0], duel(legal)
    assert maximum <= guaranteed
    return duel.cache_info().currsize


if __name__ == "__main__":
    real_three_slot_obstruction()
    unweighted = weighted = 0
    for k in range(1, 6):
        for sizes in combinations_with_replacement(range(1, 6), k):
            cells = norm([(1,)*s for s in sizes])
            b = bank(cells)
            assert box_game(cells, True) == b.__floor__()
            assert box_game(cells, False) == b.__ceil__()
            unweighted += 1
    families = [(1,), (2,), (3,), (2, 1), (4, 3, 2), (3, 1, 1)]
    for cs in combinations_with_replacement(families, 4):
        cs = norm(cs)
        b, h = bank(cs), max(map(temp, cs))
        assert b-h <= box_game(cs, True) <= b <= box_game(cs, False) <= b+h
        weighted += 1
    mixed = 0
    for sz in range(1, 5):
        for hs in combinations_with_replacement([(b, k) for b in range(1, 8) for k in range(1, 4)], sz):
            hs = capped(hs)
            v = capped_mean(hs)
            assert capped_game(hs, True) == v.__floor__()
            assert capped_game(hs, False) == v.__ceil__()
            mixed += 1
    states = sum(layer_test(n, lo, hi) for n, lo, hi in
                 [(n, 4, 7) for n in range(16, 42)] + [(45, 6, 11), (51, 7, 12)])
    print(f"{unweighted} exact uniform box games; {weighted} weighted envelopes; "
          f"{mixed} exact mixed-capacity games; {states} actual-band S-states against every reply plus pass")
