from fractions import Fraction as F
from functools import cache
from itertools import combinations
from random import Random

from core_mean import Thermo


def weighted_checks():
    rng = Random(872)
    n = 6
    pairs = list(combinations(range(n),2))
    count = 0
    for _ in range(170):
        es = [sum(1<<x for x in p) for p in pairs if rng.randrange(3)]
        w = [rng.randrange(1,10) for i in range(n)]
        if not es:
            continue
        indep = max(m.bit_count() for m in range(1<<n) if all(m&e != e for e in es))
        s = indep+1
        def wgt(mask):
            return sum(v for i,v in enumerate(w) if (mask>>i)&1)
        @cache
        def run(mask, P):
            if not mask:
                return 0
            single = [1<<i for i in range(n) if mask>>i&1]
            if not P:
                return min(run(mask^one,True) for one in single)
            active = [e for e in es if mask&e==e]
            if active:
                high = max(min(v for i,v in enumerate(w) if e>>i&1) for e in active)
                choices = [e for e in active if min(v for i,v in enumerate(w) if e>>i&1)==high]
            else:
                choices = single
            return min(wgt(e)+run(mask^e,False) for e in choices)
        bound = F(2,3)*(sum(w)-sum(sorted(w,reverse=True)[:s]))
        assert run((1<<n)-1,True) >= bound
        assert run((1<<n)-1,False) >= bound-max(w)
        count += 1
    return count


def reserve_check():
    rng = Random(872)
    qs = [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67]
    n, anchor = 100000000,10007
    es = list(combinations(qs,2))
    rng.shuffle(es)
    pairs = list(zip(es[::2],es[1::2]))
    tests = list(combinations(qs,10))
    assert all(any(set(a+b)<=set(t) for a,b in pairs) for t in tests)
    def legal(y, moves):
        return 2 <= y <= n and all(x%y and y%x for x in moves)
    for rep in range(20):
        moves = [4*q for q in qs]
        available = set(range(len(pairs)))
        protected = []
        while available:
            e = rng.choice(es)
            bad = e[0]*e[1]
            if legal(bad,moves):
                moves.append(bad)
                ix = next((j for j in available if e in pairs[j]),None)
            else:
                ix = None
            j = rng.choice(sorted(available)) if ix is None else ix
            candidates = [x for x in pairs[j] if x != e] if ix is not None else list(pairs[j])
            p = next(x for x in candidates if legal(2*x[0]*x[1], moves))
            moves.append(2*p[0]*p[1]); protected.append(p); available.remove(j)
        assert legal(8*anchor,moves)
        moves.append(8*anchor)
        actual = [p for p in protected if legal(anchor*p[0]*p[1], moves)]
        assert len(actual)==len(protected)
        assert all(any(set(p)<=set(t) for p in actual) for t in tests)
    assert legal(606,[30]) and legal(2626,[30,606]) and legal(3939,[30,606])
    assert not legal(7878,[30,606])
    return len(tests)


def row_checks():
    rng=Random(17)
    for n in range(1,8):
        for j in range(12):
            a=[rng.randrange(9) for _ in range(n)]
            w=rng.randrange(9)
            t=Thermo(n+1,[w]+a,[1,2,3,5,7,11,13,17][:n+1])
            assert t.solve((1<<(n+1))-1)[0] == F(w,2)+F(sum(a)+max(a),4)


if __name__ == "__main__":
    row_checks()
    print(f"84 exact weighted row-star means; {weighted_checks()} adversarial weighted-packing games")
    print(f"20 finite reservoir schedules each hitting all {reserve_check()} size-10 test sets after activation")
