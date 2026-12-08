from itertools import combinations
from math import isqrt, prod


def legal(n, y, history):
    return 2 <= y <= n and all(y % z and z % y for z in history)


def examples():
    ps = (3,5,7,11,13,17)
    pairs = (((7,11),(13,17)), ((3,13),(5,17)), ((3,7),(5,11)))
    assert all(any(set(a+b) <= set(W) for a,b in pairs) for W in combinations(ps,5))
    packs = [a for a,_ in pairs]
    assert all(any(set(a) <= set(W) for a in packs) for W in combinations(ps,5))
    assert not any({3,5} <= set(c) for pair in pairs for c in pair)
    n, hist = 100000, []
    spare = iter(p for p in range(50001,51000) if all(p % d for d in range(2,isqrt(p)+1)))
    p_moves = [4*p for p in ps] + [2*prod(a) for a in packs] + [8*401]
    for i,y in enumerate(p_moves):
        assert legal(n,y,hist)
        hist.append(y)
        if i+1 != len(p_moves):
            reply = next(spare)
            assert legal(n,reply,hist)
            hist.append(reply)
    assert legal(n,15,hist) and legal(n,401*15,hist)
    assert not legal(n,401*15,[*hist,15])
    n, hist = 10000,[30,606]
    assert legal(n,hist[1],hist[:1])
    assert all(legal(n,101*13*p,hist) for p in (2,3))
    assert not legal(n,101*13*6,hist)
    F,G,n = 101,103,4_000_000
    hist = []
    filler = iter(p for p in range(n//2+1, n//2+2000) if all(p%d for d in range(2,isqrt(p)+1)))
    for fixed in (F,G):
        for p in ps:
            guard = 4*fixed*p
            assert legal(n,guard,hist)
            hist.append(guard)
            z = next(filler)
            assert legal(n,z,hist)
            hist.append(z)
    for p,q in combinations(ps,2):
        for y in (2*F*p*q,G*p*q):
            assert legal(n,y,hist)
            hist.append(y)
    assert not any(legal(n,F*G*p*q,hist) for p,q in combinations(ps,2))


def matchings(xs):
    if not xs:
        yield ()
        return
    a = xs[0]
    for b in xs[1:]:
        for tail in matchings([v for v in xs if v not in (a,b)]):
            yield ((a,b),)+tail


def incompatible():
    count = 0
    for n in (4,6,8):
        families = list(matchings(list(range(n))))
        for a in families:
            for b in families:
                neighbors = [[] for _ in range(n)]
                for i,j in a+b:
                    neighbors[i].append(j)
                    neighbors[j].append(i)
                color = {}
                for root in range(n):
                    if root in color:
                        continue
                    color[root], stack = 0,[root]
                    while stack:
                        i = stack.pop()
                        for j in neighbors[i]:
                            if j not in color:
                                stack.append(j)
                                color[j] = 1-color[i]
                            assert color[i] != color[j]
                assert all(color[i]+color[j] == 1 for i,j in a+b)
                count += 1
    return count


if __name__ == "__main__":
    examples()
    print(f"three actual-board obstructions and {incompatible()} two-matching witnesses passed")
