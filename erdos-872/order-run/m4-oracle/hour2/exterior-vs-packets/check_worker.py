#!/usr/bin/env python3
"""Independent slow mixed-worker score oracle on small complete integer boards."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from random import Random
import subprocess
import sys
from tempfile import TemporaryDirectory

from run import command, read


class Slow:
    def __init__(self, n, control):
        self.n, self.control, self.sq = n, control, isqrt(n)
        self.divs = {x: [d for d in range(2, x + 1) if x % d == 0] for x in range(2, n + 1)}
        self.owner = {x: next((d for d in ds if d * self.divs[d][0] > n), 0)
                      for x, ds in self.divs.items()}
        self.live = set(self.divs)
        self.ban, self.phase, self.last = False, 0, 0
        self.cones, self.normal = {}, []
        self.bands, self.when = [], {}
        cutoff = max(d for d in range(1, n + 1) if d**100 <= n**79)
        lo = 2
        while lo <= cutoff:
            hi = min(cutoff, 13 * lo // 10)
            while hi * hi >= n * lo:
                hi -= 1
            ds = set()
            for d in range(lo, hi + 1):
                if self.owner[d] == d or (
                    not self.owner[d] and all(d % (p * p) for p in self.divs[d])
                    and all(not (n * lo * lo < d * z * hi * hi <= n * hi * hi)
                            for z in [1, *self.divs[d]])
                ):
                    ds.add(d)
            self.bands.append(ds)
            lo = hi + 1
        self.bands.append({r for r in range(cutoff + 1, n + 1) if self.owner[r] == r})
        cap = defaultdict(lambda: 1)
        self.tags = {}
        for i, ds in enumerate(self.bands):
            for d in ds:
                self.when[d] = i
        for x, actual in self.divs.items():
            listed = defaultdict(list)
            for d in actual:
                if d in self.when:
                    listed[self.when[d]].append(d)
            for group in listed.values():
                for d in group:
                    cap[d] = max(cap[d], len(group))
            if x > n // 2:
                self.tags[x] = tuple(group[0] for i, group in sorted(listed.items()) if len(group) == 1)
        self.w = {d: Fraction(c, c + 1) for d, c in cap.items()}

    def loc(self, r):
        available = [x for x in self.live if self.owner[x] == r]
        if available:
            return max(available, key=lambda x: (sum(y % x == 0 or x % y == 0 for y in available), -x))
        return None

    def disallowed(self, d):
        return self.ban and d > self.sq and self.owner[d] == 0

    def s(self):
        if self.last:
            if x := self.loc(self.last):
                return x, "service"
        while self.phase < len(self.bands):
            offers = {d for d in self.bands[self.phase] if d in self.live and not self.disallowed(d)}
            if not offers:
                self.phase += 1
                continue
            scores = Counter()
            for x, ds in self.tags.items():
                if x not in self.live or self.owner[x] in self.cones:
                    continue
                w = prod(self.w[d] for d in ds if self.when[d] > self.phase or
                         (d in self.live and not self.disallowed(d))) * 1_000_000_000
                w = int(w + Fraction(1, 2))
                for d in ds:
                    if d in offers:
                        scores[d] += w
            d = min(offers, key=lambda x: (-scores[x], x))
            if self.control and not self.ban and d > self.sq and not self.owner[d]:
                self.ban = True
                continue
            return d, "root" if self.owner[d] else "exterior_low" if d <= self.sq else "exterior_high"
        for r in self.normal:
            if x := self.loc(r):
                return x, "service"
        fallback = [d for d in self.live if d <= self.sq or self.owner[d]]
        if fallback:
            return min(fallback), "S_fallback"
        return max(self.live), "forced"

    def move(self, x, is_p):
        assert x in self.live
        if is_p:
            r = self.owner[x]
            self.last = r if self.cones.get(r) == "normal" else 0
            if r and r not in self.cones:
                if self.phase == self.when[r] and r in self.live:
                    self.cones[r] = "normal"
                    self.normal.append(r)
                else:
                    self.cones[r] = "premature"
        self.live = {y for y in self.live if y % x and x % y}


def check(binary):
    receipts = Counter()
    with TemporaryDirectory() as folder:
        for n in (105, 160, 230, 350, 850):
            for seed in range(4):
                for first in "PS":
                    for variant in ("full", "control"):
                        rng = Random(seed)
                        a = Slow(n, variant == "control")
                        trace = str(Path(folder) / "tmp.trace")
                        with subprocess.Popen(
                            [binary, str(n), first, variant, trace], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True,
                        ) as p:
                            p.stdin.write(f"1 {n}\n")
                            p.stdin.flush()
                            assert read(p).startswith("I ")
                            side = first
                            while a.live:
                                if side == "P":
                                    if seed == 0:
                                        x = max(a.live)
                                    elif seed == 1:
                                        x = rng.choice(sorted(a.live))
                                    else:
                                        old = [x for x in a.live if a.owner[x] in a.normal]
                                        x = rng.choice(sorted(old or a.live))
                                    assert command(p, f"p {x}")[0] == x
                                    a.move(x, True)
                                    side = "S"
                                else:
                                    expected = a.s()
                                    actual = command(p, "s")
                                    assert actual[:2] == expected, (n, seed, first, variant, actual, expected)
                                    receipts[expected[1]] += 1
                                    a.move(expected[0], False)
                                    side = "P"
                            p.stdin.write("f\n")
                            p.stdin.flush()
                            assert read(p).startswith("F ") and p.wait() == 0
    print("80 complete games; exact per-turn worker decisions:", dict(receipts))


if __name__ == "__main__":
    check(sys.argv[1])
