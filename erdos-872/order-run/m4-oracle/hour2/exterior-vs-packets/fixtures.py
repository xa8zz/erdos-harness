"""Deterministic finite prime families; none implements the asymptotic cutoffs."""

from collections import defaultdict
from itertools import combinations, product
from math import isqrt, log, prod


BINS = ((5, 7, 11, 13, 17), (19, 23, 29, 31, 37), (41, 43, 47, 53, 59))


def all_subsets(t):
    for length in range(1, len(t) + 1):
        yield from combinations(t, length)


def primes_through(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\0" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


def iroot3(n):
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo < hi:
        m = (lo + hi + 1) // 2
        if m**3 <= n:
            lo = m
        else:
            hi = m - 1
    return lo


def balanced_parts(group, capacity, packet_lengths):
    if capacity < 1:
        return {}
    ids = {}
    lo = 0
    for packet, length in enumerate(packet_lengths):
        hi = lo + length
        depth = 0
        while (hi - lo + (1 << depth) - 1) >> depth > capacity:
            depth += 1
        parts = [(lo, hi)]
        for _ in range(depth):
            parts = [(a, b) for c, d in parts for a, b in ((c, (c + d) // 2), ((c + d) // 2, d)) if a < b]
        for a, b in parts:
            for p in group[a:b]:
                ids[p] = (packet, a, b)
        lo = hi
    assert lo == len(group)
    return ids


class Fixture:
    def __init__(self, n, kind, q_cap, bins=BINS, custom=None, packets=None):
        self.n, self.kind, self.bins = n, kind, bins
        self.packets = packets or tuple((2, 3) if len(group) == 5 else (len(group),) for group in bins)
        self.small_primes = tuple(p for group in bins for p in group)
        small_bins = {p: i for i, group in enumerate(bins) for p in group}
        if custom is None:
            cutoff = iroot3(n * n)
            if kind == "stress-q":
                chains = list(product(bins[1], bins[2]))
            elif kind == "early-q":
                chains = list(product(*bins))
            else:
                chains = [chain for i, j in combinations(range(len(bins)), 2) for chain in product(bins[i], bins[j])]
            products = [(c, prod(c)) for c in chains]
            qs = primes_through(n // min(v for _, v in products))
            by_q = defaultdict(list)
            for q in qs:
                if q <= max(self.small_primes):
                    continue
                if kind == "large-q" and q <= cutoff:
                    continue
                if kind == "stress-q" and not (2 * isqrt(n) // 3 <= q <= isqrt(n)):
                    continue
                if kind == "early-q" and not (isqrt(n) // 12 <= q <= isqrt(n) // 5):
                    continue
                ts = [(*c, q) for c, v in products if n // 2 < v * q <= n]
                if not ts or {small_bins[p] for t in ts for p in t[:-2]} & {small_bins[t[-2]] for t in ts}:
                    continue
                by_q[q] = ts
            q_values = list(by_q)
            self.available_q = len(q_values)
            if q_cap and len(q_values) > q_cap:
                q_values = [q_values[(2 * i + 1) * len(q_values) // (2 * q_cap)] for i in range(q_cap)]
            ts = [t for q in q_values for t in by_q[q]]
        else:
            ts = list(custom)
            q_values = sorted({t[-1] for t in ts})
            self.available_q = len(q_values)
        if not ts:
            raise ValueError(f"n={n}, {kind}: finite fixture is empty")
        self.qs = set(q_values)
        self.bin_of = small_bins | {q: len(bins) + i for i, q in enumerate(q_values)}
        self.targets = {}
        self.ext = defaultdict(list)
        self.suffixes = defaultdict(list)
        self.prices = {}
        self.subsets = {}
        self.k = len(ts[0])
        for t in sorted(ts):
            label = prod(t)
            assert label not in self.targets and n // 2 < label <= n and tuple(sorted(t)) == t
            assert len(set(self.bin_of[p] for p in t)) == self.k
            self.targets[label] = t
            ws = [1., .5]
            s = [log(bins[self.bin_of[p]][0]) if p in small_bins else log(p) for p in t]
            debt = s[0]
            for i in range(1, len(t)):
                penalty = 29 * debt / (80 * s[i]) if kind == "sparse-q" else debt / ((40 if kind == "early-q" else 16) * s[i])
                w = ws[-1] * .5 - penalty
                if w <= 0:
                    raise ValueError(f"scaled renewal weight is nonpositive on {t}")
                debt += ws[-1] * s[i]
                ws.append(w)
            self.prices[label] = ws
            projects = tuple(all_subsets(t))
            self.subsets[label] = projects
            for u in projects:
                self.ext[u].append(label)
            for h in range(self.k + 1):
                self.suffixes[t[h:]].append(label)
        self.ext[()] = list(self.targets)
        assert all(ts == self.ext[s] for s, ts in self.suffixes.items())
