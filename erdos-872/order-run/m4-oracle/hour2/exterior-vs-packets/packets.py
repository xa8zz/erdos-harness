"""Finite tagged suffix draft, with native probes for all actual moves."""

from collections import Counter
from functools import cache
import heapq
from math import prod

from fixtures import all_subsets, balanced_parts


class Planner:
    def __init__(self, fixture, first=None):
        self.f = fixture
        self.live = set(fixture.targets)
        self.forbidden = set()
        reserves = [p for p in (2, 3, 5, 7, 11, 13, 17, 19) if p < min(fixture.small_primes)]
        self.tag = next((p for p in reserves if first is None or first % p), None)
        if self.tag is None:
            raise ValueError(f"no reserved tag below all modeled primes after first={first}")
        self.stats = Counter()
        self.dead_by_stage = Counter()
        self.exposures = Counter()
        self.root = Node(self, ())

    @cache
    def parts(self, pivot_bin, fixed):
        group = self.f.bins[pivot_bin]
        space = self.f.n // (prod(fixed) * self.tag ** (self.f.k - len(fixed) - 1))
        cap = 0
        while space >= group[-1]:
            cap += 1
            space //= group[-1]
        return balanced_parts(group, cap, self.f.packets[pivot_bin])

    def key(self, thin, suffix):
        a, *rest = thin
        pivot = self.f.bin_of[a]
        fixed = (*rest, *suffix)
        part = self.parts(pivot, fixed).get(a)
        return (tuple(rest), pivot, part) if part is not None else None

    def positive(self, thin):
        return self.f.ext.get(thin) and not any(u in self.forbidden for u in all_subsets(thin))

    def decode(self, x):
        e = 0
        while x % self.tag == 0:
            x //= self.tag
            e += 1
        parts = {}
        for p in self.f.small_primes:
            if x % p == 0:
                parts.setdefault(self.f.bin_of[p], []).append(p)
                x //= p
        if x in self.f.qs:
            parts[self.f.bin_of[x]] = [x]
            x = 1
        if x != 1 or not parts or e + len(parts) > self.f.k:
            return None
        if any(len(ps) > 1 for k, ps in parts.items() if k != min(parts)):
            return None
        return parts

    def exposure(self, role, stage, thin):
        count = sum(x in self.live for x in self.f.ext.get(thin, ()))
        self.exposures[role, stage, "events"] += 1
        self.exposures[role, stage, "live_incidence"] += count

    def observe(self, event, s):
        x, role, exact, _, removed = event
        for t in removed:
            if t not in self.live:
                raise AssertionError(("target removed twice", x, t))
            self.live.remove(t)
            stage = self.root.stage(self.f.targets[t])
            key = "exact" if exact and x == t else "killed"
            self.dead_by_stage[role, stage, key] += 1
        if s:
            self.root.receive(self.decode(x), role)

    def propose(self, raw, occupied, submit):
        x = prod(raw) * self.tag ** (self.f.k - occupied)
        if not 2 <= x <= self.f.n:
            raise AssertionError(("oversize proposal", x, raw))
        event = submit(x)
        if isinstance(event, int):
            if event % x:
                raise AssertionError(("unrouted strict divisor", x, raw, event))
            self.stats["virtual"] += 1
            return None
        self.observe(event, False)
        return event

    def target_price(self, x, h):
        t = self.f.targets[x]
        v = self.f.prices[x][h]
        for e in self.f.subsets[x]:
            i = t.index(e[0])
            if i < h and e in self.forbidden:
                v -= self.f.prices[x][i] / 2 ** (h - i)
        return v


class Node:
    def __init__(self, planner, suffix):
        self.p, self.suffix = planner, suffix
        self.h = h = planner.f.k - len(suffix)
        f = planner.f
        ts = f.suffixes[suffix]
        self.virgin = {f.targets[x][h - 1] for x in ts} if h else set()
        self.child_bins = {f.bin_of[a] for a in self.virgin}
        self.active = {}
        self.forced = None
        self.prephase = True
        self.opened = self.ended = False
        self.closed = set()
        self.cells = {}
        for x in ts:
            lower = f.targets[x][:max(h - 1, 0)]
            if any(f.bin_of[a] in self.child_bins for a in lower):
                raise AssertionError(("ambiguous child window", suffix, x))
            for u in all_subsets(lower):
                key = planner.key(u, suffix)
                if key is None:
                    raise AssertionError(("no unit capacity", suffix, u, planner.tag))
                self.cells.setdefault(key, set()).add(u[0])
        self.queue = []
        for key, values in self.cells.items():
            v = 0.
            for a in sorted(values):
                e = (a, *key[0], *suffix)
                c = 0.
                for x in f.ext[e]:
                    i = f.targets[x].index(a)
                    c += f.prices[x][i] / 2 ** (h - 1 - i)
                v = max(v, c)
            self.queue.append((-v, key))
        heapq.heapify(self.queue)
        self.draft = [(-sum(f.prices[x][h - 1] for x in f.suffixes[(a, *suffix)]), a) for a in self.virgin]
        heapq.heapify(self.draft)

    def candidate_child(self):
        p = self.p
        while self.draft:
            bound, a = heapq.heappop(self.draft)
            if a not in self.virgin:
                continue
            s = (a, *self.suffix)
            if not p.positive(s):
                self.virgin.remove(a)
                p.stats["prohibited_child"] += 1
                continue
            val = -max(0., sum(p.target_price(x, self.h - 1) for x in p.f.suffixes[s]))
            if abs(val - bound) > 1e-10:
                heapq.heappush(self.draft, (val, a))
                continue
            self.virgin.remove(a)
            return a
        return None

    def step(self, submit):
        p = self.p
        if self.ended:
            return None
        if not self.opened:
            self.opened = True
            self.ended = not self.h
            if (event := p.propose(self.suffix, len(self.suffix), submit)) is not None or self.ended:
                return event
        while self.queue:
            _, key = heapq.heappop(self.queue)
            self.closed.add(key)
            fixed = (*key[0], *self.suffix)
            ps = tuple(a for a in sorted(self.cells[key]) if p.positive((a, *fixed)))
            if not ps:
                continue
            p.stats["nonempty_cells"] += 1
            p.stats["fat_cells"] += len(ps) > 1
            p.stats[f"packet_type_{key[2][0]}"] += 1
            if (event := p.propose((*ps, *fixed), len(fixed) + 1, submit)) is not None:
                p.stats["fat_actual"] += len(ps) > 1
                return event
        self.prephase = False
        while True:
            if self.forced is not None:
                a, self.forced = self.forced, None
            elif (a := self.candidate_child()) is not None:
                self.active[a] = Node(p, (a, *self.suffix))
            elif self.active:
                a = next(iter(self.active))
            else:
                self.ended = True
                return None
            child = self.active[a]
            event = child.step(submit)
            if child.ended:
                del self.active[a]
            if event is not None:
                return event

    def receive(self, parts, role):
        if not parts or self.ended or not self.h:
            return
        p = self.p
        child = [a for i, ps in parts.items() if i in self.child_bins for a in ps]
        if child:
            if len(child) != 1:
                return
            a = child[0]
            if a in self.virgin:
                self.virgin.remove(a)
                stage = "prephase_virgin" if self.prephase else "draft_virgin"
                p.exposure(role, stage, (a, *self.suffix))
            elif a in self.active:
                self.forced = a
                p.stats["routes_open"] += 1
                self.active[a].receive(parts, role)
            return
        if not self.prephase:
            return
        suffix_bins = {p.f.bin_of[a] for a in self.suffix}
        groups = [ps for i, ps in sorted(parts.items()) if i not in suffix_bins]
        if not groups or any(len(ps) != 1 for ps in groups[1:]):
            return
        pivot = groups[0]
        rest = tuple(ps[0] for ps in groups[1:])
        keys = {p.key((a, *rest), self.suffix) for a in pivot}
        if len(keys) == 1:
            key = next(iter(keys))
            if key is not None and key in self.cells and key not in self.closed:
                thin = (pivot[0], *rest, *self.suffix)
                if p.positive(thin):
                    p.forbidden.add(thin)
                    stage = "prephase_compound" if len(pivot) > 1 else "prephase_skinny"
                    p.exposure(role, stage, thin)

    def stage(self, t, inside=False):
        if self.ended or not self.h:
            return "open" if inside and not self.h else "closed_or_abandoned"
        a = t[self.h - 1]
        if a in self.active:
            return self.active[a].stage(t, inside=True)
        if self.prephase:
            return "open_prephase" if inside else "prephase"
        if a in self.virgin:
            return "open_virgin" if inside else "virgin"
        return "closed_or_abandoned"
