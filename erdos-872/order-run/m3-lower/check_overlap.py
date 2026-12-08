"""Nonlaminar interval covers: exact renewal dual and actual integer schedules."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import factorial, floor, log, prod

from check_rankfree import Board, Node
from check_renewal import last_true


def dual(num, den, M, S, N):
    jmax = last_true(2*M, lambda j: j**den*5**num <= M**den*6**num)
    ts = [1+last_true(2*S, lambda z: z**num*M**den < j**den*S**num)
          for j in range(2, jmax+1)]
    ratios = []
    for i in range(N//2):
        total = 0
        for z in ts:
            h = S*N+z*i
            A, B, F = 16*h-13*z*N, 32*h, 1600*N*(S+z)
            assert A > 0
            left, right = (B*(S+z))**num, S**den*(A*S)**num
            w = last_true(S, lambda w: w**den*left <= right)
            total += A*w*(F+7*A)//(B*F)
        ratios.append(Q(den*total, num*M*S)/(1+Q(7*(i+1), 50*N)))
    return jmax, min(ratios)


def old_ceiling():
    assert sum(Q(25,36)**j/factorial(j) for j in range(6)) > 2
    M, S, total = 256, 10**4, 0
    for j in range(M):
        z = last_true(S, lambda z: z**11*M**35 <= j**35*S**11)
        A, B = 25*S-18*z, 50*(S+z)
        w = 1+last_true(S, lambda w: w**35*B**11 <= S**35*A**11)
        total += A*w
    result = Q(35*total, 11*M*50*S**2)
    assert result == Q(1372301794003, 1408000000000) < 1
    return result


def debt():
    tested = 0
    for choices in product((Q(6,5), Q(1), Q(1,2), Q(1,9)), repeat=5):
        s, w, z, u = [Q(1)], [Q(1), Q(1,2)], Q(2), Q(1,2)
        for t in choices:
            s.append(z*s[-1]/t)
            R = sum(s[:-1])/s[-1]
            assert R == t*u <= Q(3, 5)
            v = Q(1,2)-Q(13,32)*t/(1+t*u)
            assert v > 0
            assert w[-1]*v == w[-1]/2-Q(13,32)*sum(a*b for a,b in zip(w,s[:-1]))/sum(s)
            w.append(w[-1]*v)
            z = (1+t)/v
            u = v*(1+t*u)/(1+t)
            assert z == sum(a*b for a,b in zip(w,s))/(s[-1]*w[-1])
            assert u == (1+R)/z <= Q(1,2)
            tested += 1
    return tested


def cover():
    cases = 0
    for N in range(1, 85):
        for width in range(1, 28):
            for stride in range(width//2+1, width+1):
                for start in range(N):
                    old = (start//stride)*stride
                    end = min(N, start+width-stride+1)
                    assert old <= start < end <= min(N, old+width)
                    assert old+width <= old+2*stride
                    cases += 1
    return cases


class OverlapNode(Node):
    def keys(self, u):
        b = self.b
        A = b.bin_of[u[0]]
        group = b.bins[A]
        upper = log(group[-1])
        log_x = log(b.n)-log(prod(self.s))
        fixed = prod(u[1:] + self.s)
        width = floor((log(b.n)-log(fixed)-b.reserve)/upper)
        stride = floor(log_x/(1.61*upper))+1
        if width <= 0:
            return ()
        assert width < 2*stride
        i = group.index(u[0])
        first = max(0, (i-width+stride)//stride)
        last = i//stride
        ks = tuple((u[1:], A, j) for j in range(first, last+1))
        b.stats["two_window_hits"] += len(ks) == 2
        return ks

    def color(self, key):
        c = key[2] % 2
        self.b.stats[f"window_color_{c}"] += 1
        return c


class OverlapBoard(Board):
    def __init__(self, n, bins, targets, seed, first, mode, weights):
        self.tags = tuple(p for p in (2, 3, 5, 7, 11) if first is None or first % p)[:2]
        self.reserve = len(targets[0])*log(prod(self.tags))
        self.enriched = False
        super().__init__(n, bins, targets, seed, first, mode, weights)
        assert self.tag == self.tags[0] and self.tags[1] not in self.bin_of

    def node(self, suffix):
        return OverlapNode(self, suffix)

    def multiplier(self, size, color):
        if not size:
            return prod(self.tags)**self.k
        if size == self.k:
            return 1
        a, b = self.tags
        h = self.k-size-1
        return a**(h+color)*b**(h+1-color)

    def decode(self, y):
        if y is None:
            return None
        b, e = self.tags[1], 0
        while not y % b:
            y //= b
            e += 1
        return super().decode(y) if e <= self.k else None

    def attack(self):
        if self.mode != "passes" and not self.enriched:
            self.enriched = True
            extra = [z*self.tags[1] for z in self.catalog if z*self.tags[1] <= self.n]
            self.catalog = sorted(set(self.catalog)|set(extra))
        return super().attack()


def replays():
    from sympy import nextprime
    def primes(base, width):
        ps = []
        for _ in range(width):
            base = int(nextprime(base))
            ps.append(base)
        return tuple(ps)
    small = [primes(2**b, w) for b,w in ((23, 36), (49, 7), (110, 12))]
    n = 2**1050
    large = {(i,j): primes(4*n//(5*small[i][0]*small[j][0]), 2)
             for i,j in combinations(range(3), 2)}
    bins = sorted(small+[(q,) for qs in large.values() for q in qs], key=lambda ps: ps[0])
    targets, weights = [], {}
    for (i,j), qs in large.items():
        a, c = log(small[i][0]), log(small[j][0])
        t, u = 2*a/c, .5
        v = .5-13*t/(32*(1+t*u))
        z, u = (1+t)/v, v*(1+t*u)/(1+t)
        assert t <= 1.2 and v > 0
        for triple in product(small[i], small[j], qs):
            if n//2 < prod(triple) <= n:
                targets.append(triple)
                t = z*c/log(triple[-1])
                root = .5-13*t/(32*(1+t*u))
                assert root > 0
                weights[triple] = (1, .5, .5*v, .5*v*root)
    total = Counter()
    for i, mode in enumerate(("passes", "quiet", "mixed", "mixed", "quiet", "mixed")):
        b = OverlapBoard(n, bins, targets, 872+i, (None, 2, 6)[i%3], mode, weights)
        total.update(b.run())
    assert all(total[k] for k in ("two_window_hits", "window_color_0", "window_color_1",
                                  "compound_forbidden", "exact", "fat_claims"))
    return len(targets), total


if __name__ == "__main__":
    for args, expected in (((5, 16, 512, 10**4, 40), (542, Q(179179, 178400))),
                           ((11, 35, 2048, 10**5, 128), (2168, Q(482390727, 482099200)))):
        jmax, row = dual(*args)
        assert (jmax, row) == expected and row > 1
        print(f"b={args[0]}/{args[1]}: {args[-1]//2} exact dual rows; minimum {row} = {float(row):.12f} > 1")
    print(f"old limiting laminar kernel at 11/35 ≤ {old_ceiling()} < 1")
    print(f"{debt()} exact overlap-debt transitions; {cover()} interval containment cases")
    size, stats = replays()
    print(f"6 two-color overlapping real-integer schedules on {size} targets: {dict(sorted(stats.items()))}")
