"""Exhaust every threshold on small boards, using the divisor definition of F."""

from math import isqrt


def main(nmax=320):
    least = [next((p for p in range(2, x+1) if x % p == 0), 1) for x in range(nmax+1)]
    divisors = [[d for d in range(1, x+1) if x % d == 0] for x in range(nmax+1)]
    ss = [max([1] + [d*least[d] for d in ds if d > 1]) for ds in divisors]
    pairs = 0
    for n in range(2, nmax+1):
        roots = {t for t in range(2, n+1)
                 if ss[t] > n and all(ss[d] <= n for d in divisors[t] if d < t)}
        q = []
        for x in range(1, n+1):
            actual = roots.intersection(divisors[x])
            assert len(actual) <= 1
            assert bool(actual) == (ss[x] > n)
            q.append(n // actual.pop() if actual else 0)
        for a in range(2, n+1):
            X = n // a
            h = sum(ss[x] <= n for x in range(1, X+1))
            assert X == h + sum(X//r for r in roots if r <= X)
            assert sum(u < a for u in q) <= n - a*X + a*h
            pairs += 1
        assert all(n//r <= isqrt(n) for r in roots)
    print(f"{pairs} exact (N,A) pairs; uniqueness, uncovered set, and dilation passed")


if __name__ == "__main__":
    main()
