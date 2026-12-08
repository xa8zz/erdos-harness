"""Attack all divisors of every carrier in a sparse, nonuniform synthetic tuple family."""

from itertools import combinations, product
from math import prod
from random import Random


def subsets(seq, empty=True):
    return (z for i in range(0 if empty else 1, len(seq)+1) for z in combinations(seq, i))


def main():
    rng = Random(872051)
    primes = [(3, 5, 7, 11), (13, 17, 19, 23), (29, 31), (37, 41)]
    loc = {p: i for i, row in enumerate(primes) for p in row}
    k = len(primes)
    tuples = [frozenset(t) for t in product(*primes)]
    trials = uses = forbidden = 0
    for _ in range(50):
        F = [t for t in tuples if rng.random() < rng.uniform(.2, .9)]
        prev = [frozenset(rng.sample(sorted(t), rng.randint(1, k))) for t in rng.choices(F, k=4)]
        later = prev + [frozenset(rng.sample(sorted(t), rng.randint(1, k))) for t in rng.choices(F, k=3)]

        def carrier(support, fixed, pivot_batch, bans):
            retained = []
            for a in pivot_batch:
                thin = frozenset((*fixed, a))
                if any(thin <= t for t in F) and not any(b <= thin for b in bans):
                    retained.append(a)
            if not retained:
                return frozenset(), 0
            vals = frozenset((*fixed, *retained))
            return vals, 2**(k-len(support))*prod(vals)

        def cells(support):
            i = min(support)
            missing = set(range(k))-set(support)
            h = max(missing, default=-1)
            size = 2**max(0, h-i)
            fidx = sorted(set(support)-{i})
            for fixed in product(*(primes[x] for x in fidx)):
                for pos in range(0, len(primes[i]), size):
                    yield fixed, primes[i][pos:pos+size]

        # A reply dividing a prospective carrier determines one old canonical cell.
        for future_support in subsets(list(range(k)), False):
            for fixed, batch in cells(future_support):
                future, witness = carrier(future_support, fixed, batch, later)
                if not future:
                    continue
                for raw in subsets(sorted(future), False):
                    atk = frozenset(raw)
                    support = sorted({loc[p] for p in atk})
                    if len(support) == k:
                        continue
                    i = min(support)
                    piv = sorted(p for p in atk if loc[p] == i)
                    others = tuple(sorted(atk-set(piv)))
                    frac = max(set(range(k))-set(support))
                    size = 2**max(0, frac-i)
                    start = primes[i].index(piv[0])//size*size
                    old_batch = primes[i][start:start+size]
                    assert set(piv) <= set(old_batch)
                    old, oldnum = carrier(support, others, old_batch, prev)
                    for powers in range(k+1):
                        y = 2**powers * prod(atk)
                        if witness % y == 0:
                            uses += 1
                            assert oldnum and oldnum % y == 0, (old, future, y)
                    # Any ONE attacking pivot choice forbids this same attack downstream.
                    for a in piv:
                        ban = frozenset((*others, a))
                        _, newnum = carrier(future_support, fixed, batch, later+[ban])
                        assert not newnum or newnum % prod(atk), (future, atk, ban)
                        forbidden += 1
                trials += 1
    print(trials, "later carriers;", uses, "actual-divisibility shadow checks;",
          forbidden, "single-skinny removals; no violations")


if __name__ == "__main__":
    main()
