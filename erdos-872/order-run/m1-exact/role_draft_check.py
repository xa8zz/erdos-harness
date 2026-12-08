"""Finite checks for singleton caps, ghost holes, sliding spans & lazy service."""

from itertools import combinations
from random import Random


def covers(x, length, width, stride):
    return x % stride + length <= width


def windows():
    tested = bad_trials = 0
    for d in range(1,70):
        for k in range(2,65):
            for w in [d+k-1, d+k, d+k+1]:
                bad = [x for x in range(d) if not covers(x,k+1,w,d)]
                assert not any(not covers(x,k,w,d) for x in range(d))
                assert bad == ([d-1] if w==d+k-1 else [])
                tested += d
                bad_trials += bool(bad)
    return tested, bad_trials


def quota():
    total = 0
    for k in range(1,10):
        labels = range(k+1)
        for h in range(k+2):
            for holes in combinations(labels,h):
                live = set(labels)-set(holes)
                for hit in [None, *live]:
                    remain = live-{hit}
                    achieved = min(k,len(remain))
                    assert achieved <= k and achieved >= k-h
                    assert (k+1)*achieved >= k*len(live)-h
                    total += 1
    return total


def sorted_group(rng):
    for _ in range(5000):
        k = rng.randrange(1,16)
        w = sorted((rng.randrange(1000) for _ in range(rng.randrange(1,160))), reverse=True)
        loss = sum(w[i] for i in range(0,len(w),k+1))
        assert (k+1)*loss <= sum(w)+k*w[0]


def lazy(rng):
    paid = excepted = covered = 0
    for _ in range(300):
        n, m = 17, 64
        atom = [False]*n
        owner = [rng.randrange(n) for _ in range(m)]
        done = [False]*m
        hits = [0]*m
        exceptions = set()
        while not all(done):
            if rng.randrange(8)==0:
                atom[rng.randrange(n)] = True
                continue
            unseen = [i for i,a in enumerate(done) if not a]
            e = rng.choice(unseen)
            f = owner[e]
            if atom[f]:
                hits[e] += 1
                done[e] = True
                paid += 1
            else:
                assert f not in exceptions
                exceptions.add(f)
                atom[f] = True
                excepted += 1
        assert max(hits)==1 and len(exceptions)<=n
        covered += m
    return paid, excepted, covered


if __name__ == "__main__":
    rng = Random(872)
    n,b = windows()
    print(n,"residue tests;",b,"tight grids each with exactly one bad start")
    print(quota(),"exhaustive ghost-group/one-hit states")
    sorted_group(rng)
    print("5000 sorted-weight quota bounds")
    print("reactive service paid/exceptions/finished:",*lazy(rng))
