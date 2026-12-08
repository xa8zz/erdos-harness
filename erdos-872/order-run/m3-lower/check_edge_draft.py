from functools import lru_cache
from itertools import combinations
from math import comb, prod
from random import Random


def exact_graphs():
    count = 0
    for n in (3,4,5):
        edges, full = list(combinations(range(n),2)), (1 << n)-1
        for mask in range(1, 1 << len(edges)):
            pays = [(1 << a)|(1 << b) for j,(a,b) in enumerate(edges) if mask >> j & 1]
            @lru_cache(None)
            def value(P,S,turn):
                U = [i for i in range(n) if not (P|S) >> i & 1]
                if not U:
                    return sum(e & P == e for e in pays)
                if turn:
                    return min(value(P,S|(1<<i),False) for i in U)
                return max(value(P|sum(1<<i for i in pack),S,True)
                           for pack in combinations(U,min(2,len(U))))
            assert 3*value(0,0,False) >= len(pays)
            count += 1
    return count


def weighted_edges():
    rng, cases = Random(872), 0
    for _ in range(5000):
        n = rng.randrange(2, 10)
        owned = {i for i in range(n) if rng.random() < .25}
        virgin = set(range(n))-owned
        if not virgin:
            continue
        weights = {e:rng.randrange(10) for e in combinations(range(n),2)}
        blocked = {e for e in combinations(sorted(virgin),2) if rng.random() < .3}
        def potential(O,U,B):
            degree = {i:sum(w for e,w in weights.items() if i in e and set(e)<=O|U) for i in O|U}
            value = sum((1+len(set(e)&O))*w for e,w in weights.items() if set(e)<=O|U)
            return value-sum(min(degree[i],degree[j]) for i,j in B if {i,j}<=U)
        d = {i:sum(w for e,w in weights.items() if i in e) for i in virgin}
        i = max(virgin,key=d.get)
        take = {i}
        neighbors = [p for p in virgin-{i} if tuple(sorted((i,p))) not in blocked]
        if neighbors:
            take.add(max(neighbors,key=d.get))
        U, O = virgin-take, owned|take
        before = potential(owned,virgin,blocked)
        assert potential(O,U,blocked) >= before
        assert all(potential(O,U-{j},blocked) >= before for j in U)
        for e in combinations(sorted(U),2):
            old = weights[e]
            weights[e] = 0
            assert potential(O,U,blocked|{e}) >= before
            weights[e] = old
        cases += 1
    return cases


def actual_triangle():
    n, ps = 1600, (29,31,37)
    targets = [prod(e) for e in combinations(ps,2)]
    legal = lambda y,h: all(y % z and z % y for z in h)
    assert all(n//2 < t <= n for t in targets)
    for first in range(2,n+1):
        if first in ps:
            assert sum(legal(t,[first]) for t in targets) <= 1
            continue
        q = next(p for p in ps if legal(p,[first]))
        assert sum(t == first or legal(t,[first,q]) for t in targets) <= 1
    for b in range(2,12):
        for r in range(1,b+1):
            assert comb(b,r)*(b+1) == comb(b+1,r)*(b+1-r)
    return n-1


if __name__ == "__main__":
    print(f"exact edge-score minimaxes: {exact_graphs()} graphs")
    print(f"weighted edge-payoff states with compound blockers: {weighted_edges()}")
    print(f"sharp arithmetic triangle: {actual_triangle()} legal first moves checked")
