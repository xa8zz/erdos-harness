"""Randomized integer worker/service audit; all ledger comparisons are exact."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt
from random import Random

from interdiction_replay import Board


class Audit:
    def __init__(self, n):
        self.n, self.b = n, Board(n)
        b = self.b
        self.ds = [b.divisors(i) if i else [] for i in range(n+1)]
        self.roots = {r for r in b.owner if r}
        self.bands = []
        self.phase = {}
        self.h = {}
        cut = int(n**.79)
        lo = 2
        while lo <= cut:
            hi = min(cut, max(lo, lo*13//10))
            while hi*hi >= n*lo:
                hi -= 1
            assert hi >= lo
            slots = {r for r in self.roots if lo <= r <= hi}
            for d in range(lo, hi+1):
                if b.owner[d] or any(n*lo*lo < d*z*hi*hi <= n*hi*hi for z in self.ds[d]):
                    continue
                if all(p == 1 or d%(p*p) for p in self.ds[d]):
                    slots.add(d)
            caps = {d:1 for d in slots}
            for y in range(2, n+1):
                dset = slots.intersection(self.ds[y])
                if dset & self.roots:
                    assert len(dset) == 1
                for d in dset:
                    caps[d] = max(caps[d], len(dset))
            for d in slots:
                self.phase[d] = len(self.bands)
                self.h[d] = F(caps[d], caps[d]+1)
            self.bands.append(slots)
            lo = hi+1
        self.bands.append({r for r in self.roots if r > cut})
        for r in self.bands[-1]:
            self.h[r] = F(1,2)
            self.phase[r] = len(self.bands)-1
        self.tags = {}
        for x in range(n//2+1, n+1):
            digs = [[d for d in self.ds[x] if d in s] for s in self.bands]
            ds = tuple(g[0] for g in digs if len(g) == 1)
            r = b.owner[x]
            assert r in ds and all(self.phase[d] < self.phase[r] for d in ds if d != r)
            self.tags[x] = ds

    def run(self, seed):
        n, b, rng = self.n, self.b, Random(seed)
        live = set(range(2, n+1))
        act, rogue = set(), set()
        bank, receipts, prior, active_i = F(), Counter(), F(), 0
        issued = F()
        def masses():
            worth = Counter()
            total = bank
            for t, ds in self.tags.items():
                if t not in live or b.owner[t] in act or b.owner[t] in rogue:
                    continue
                w = F(1+((t+seed)%7))
                for d in ds:
                    when = self.phase[d]
                    if when > active_i or (when == active_i and d in live):
                        w *= self.h[d]
                total += w
                for d in ds:
                    if self.phase[d] == active_i and d in live:
                        worth[d] += w
            return total, worth
        def erase(y):
            live.difference_update(self.ds[y])
            live.difference_update(range(y, n+1, y))
        initial, _ = masses()
        while active_i < len(self.bands):
            current = live & self.bands[active_i]
            if not current:
                old, _ = masses()
                active_i += 1
                new, _ = masses()
                prior += max(0, new-old)
                continue
            before, weights = masses()
            s = max(sorted(current), key=weights.__getitem__)
            erase(s)
            after_s, _ = masses()
            assert before-after_s >= weights[s]
            if not b.owner[s] and s > isqrt(n):
                receipts["exterior_S_above_sqrt"] += 1
            current_roots = current & self.roots
            while live:
                returning = sorted(y for y in live if b.owner[y] in act)
                same = sorted(y for y in live if y != b.owner[y]
                              and b.owner[y] in current_roots
                              and b.owner[y] not in act|rogue)
                outside = sorted(y for y in live if not b.owner[y])
                if returning and rng.random() < .7:
                    options = returning
                elif same and rng.random() < .88:
                    options = same
                elif outside and seed % 2 == 0:
                    options = outside
                else:
                    options = sorted(live)
                y = rng.choice(options)
                r = b.owner[y]
                if r in act:
                    assert not (self.bands[active_i] & live).intersection(self.ds[y])
                    erase(y)
                    choices = sorted(x for x in live if b.owner[x] == r)
                    if choices:
                        erase(rng.choice(choices))
                        receipts["compressed_local_pairs"] += 1
                        assert masses()[0] <= after_s
                        continue
                    break
                if r and r not in rogue:
                    if self.phase[r] > active_i:
                        rogue.add(r)
                        receipts["premature_entries"] += 1
                    else:
                        assert self.phase[r] == active_i
                        bank += sum(1+((t+seed)%7) for t in self.tags if t in live and b.owner[t] == r)
                        act.add(r)
                        receipts["normal_entries"] += 1
                erase(y)
                break
            after_pair, _ = masses()
            assert after_pair <= before, (seed, active_i, s, after_pair-before)
            issued += before-after_pair
        assert bank+issued <= initial+prior
        return receipts


if __name__ == "__main__":
    totals = Counter()
    jobs = [(105, 20), (160, 20), (230, 12), (350, 8), (850, 4)]
    for n, reps in jobs:
        a = Audit(n)
        for seed in range(reps):
            totals.update(a.run(seed))
    print(f"{sum(v for _,v in jobs)} legal integer worker/service runs:", dict(totals))
