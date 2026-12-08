"""Falsifier for replacing all blocking slots by distinct prime divisors in A1's bank."""

import functools
import sys


def all_target_witness():
    n = 66
    primes = [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]
    targets = {t for t in range(n//2+1,n+1) if all(t%(p*p) for p in primes if p*p<=t)}
    slots = {t:{p for p in primes if p<t and t%p==0} for t in targets}
    board,marks = set(range(2,n+1)),set()
    for p,s in ((42,4),(55,13),(51,19)):
        marks |= slots[p]
        for x in (p,s):
            assert x in board
            board = {y for y in board if y%x and x%y}
    f = board & targets
    mass = lambda ts,c:sum(8 >> len(slots[t]-c) for t in ts)
    for x in f:
        s = 23 if x==66 else 22
        assert s in board and x%s and s%x
        f2 = {t for t in f-{x} if t%s and s%t}
        assert 8*(1+(s in f))+mass(f2,marks|slots[x])-mass(f,marks) <= -4
    print("n=66: every one of 13 live squarefree target choices loses at least 1/2 bank")


def search(n, depth, squarefree=False):
    primes = [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]
    top = [t for t in range(n//2+1,n+1) if t>=2 and
           (not squarefree or all(t%(p*p) for p in primes if p*p<=t))]
    ds = {t:{p for p in primes if p<t and t%p==0} for t in top}
    scale = 1 << max(map(len,ds.values()))
    conflict = {x:sum(1<<y for y in range(2,n+1) if y%x==0 or x%y==0) for x in range(2,n+1)}
    start = (1<<(n+1))-4

    @functools.cache
    def rec(live, marked, left):
        f = [t for t in top if live>>t&1]
        if not f or not left:return None
        marks = set(marked)
        w = {t:scale >> len(ds[t]-marks) for t in f}
        pool, prefix = f, set()
        while True:
            slots = set.union(*(ds[t] for t in pool)) - marks - prefix
            if not slots:break
            v = max(slots,key=lambda d:(sum(w[t] for t in pool if d in ds[t]),-d))
            prefix.add(v)
            pool = [t for t in pool if v in ds[t]]
        picked = max(pool)
        after = live & ~conflict[picked]
        new_marks = tuple(sorted(marks|ds[picked]))
        wp = {t:scale >> len(ds[t]-set(new_marks)) for t in f if t!=picked}
        replies = [s for s in range(2,n+1) if after>>s&1]
        for s in replies:
            next_live = after & ~conflict[s]
            delta = scale*(1+(s in w)) + sum(a for t,a in wp.items() if next_live>>t&1) - sum(w.values())
            if delta<0:return [(picked,s)],(delta,scale,tuple(marks),tuple(sorted(prefix)),tuple(t for t in wp if not next_live>>t&1))
        for s in replies:
            child = rec(after & ~conflict[s],new_marks,left-1)
            if child:return [(picked,s),*child[0]],child[1]
        return None
    return rec(start,(),depth)


if __name__=="__main__":
    all_target_witness()
    for n in range(2,151):
        witness=search(n,4,"squarefree" in sys.argv)
        if witness:
            print(f"n={n}, rounds={witness[0]}, (scaled delta, scale, old marks, new prefix, other targets lost)={witness[1]}")
            break
