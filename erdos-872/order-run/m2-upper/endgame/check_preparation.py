from itertools import combinations, product
from math import prod


def subsets(xs):
    return [s for k in range(len(xs) + 1) for s in combinations(xs, k)]


def graph_check():
    n = 0
    for edges in subsets(list(product(range(2), range(3)))):
        both = sum((0, i) in edges and (1, i) in edges for i in range(3))
        circulation = False
        for vals in product((-1, 0, 1), repeat=len(edges)):
            if not any(vals):
                continue
            ix = [0, 0]
            types = [0, 0, 0]
            for (i, j), v in zip(edges, vals):
                ix[i] += v
                types[j] += v
            circulation |= not (any(ix) or any(types))
        assert circulation == (both >= 2)
        n += 1
    return n


def nested_check():
    n = 0
    for ks in product(range(1, 4), repeat=4):
        box = list(product(*(range(k) for k in ks)))
        for point in box:
            for loose in range(1, 4):
                for fine in range(loose, 4):
                    assert point[:fine][:loose] == point[:loose]
                    assert sum(x[:loose] == point[:loose] for x in box) == prod(ks[loose:])
                    n += 1
    return n


if __name__ == "__main__":
    for d in range(1, 30):
        for old in range(100):
            assert (old + d) * 2**old <= (d + 3) * 3**old
    print(graph_check(), "option graphs and", nested_check(), "nested-box row checks passed")
