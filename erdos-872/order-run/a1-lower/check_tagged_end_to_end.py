"""Play the complete tagged strategy on finite, genuine integer boards.

The batch base here is 2 to exercise nontrivial splitting on small boards;
the asymptotic theorem uses 64. No phantoms are counted as actual moves.
"""

from itertools import combinations, product
from fractions import Fraction
from math import prod
from random import Random


class Board:
    def __init__(self, parts, n, seed, first_s=None):
        self.parts = parts
        self.k = len(parts)
        self.n = n
        self.rng = Random(seed)
        self.targets = [frozenset(s) for s in product(*parts) if n // 2 < prod(s) <= n]
        self.tag = next(p for p in (2, 3, 5, 7, 11, 13, 17, 19) if first_s is None or first_s % p)
        self.played = [] if first_s is None else [first_s]
        self.forbidden = set()
        self.closed = set()
        self.virtual = self.exact = self.neutral = 0
        self.root = Node(self, self.k, ())
        self.samples = self.opponent_pool()
        if first_s is not None:
            self.exact += any(prod(t) == first_s for t in self.targets)
            report = self.threat(first_s)
            if report is not None:
                self.root.receive(report)

    def projections(self, sups):
        for a in product(*(self.parts[i] for i in sups)):
            yield frozenset(a)

    def value(self, prefix):
        return sum(prefix <= t for t in self.targets)

    def positive(self, skinny):
        return self.value(skinny) and not any(e <= skinny for e in self.forbidden)

    def set_carrier(self, raw, support_size):
        z = prod(raw) * self.tag ** (self.k - support_size)
        assert 2 <= z <= self.n, ("capacity", z, self.n, raw)
        assert not any(z % t == 0 and t != z for t in self.played), ("illegal predecessor", raw, z, self.played)
        if any(t % z == 0 for t in self.played):
            self.virtual += 1
            return None
        self.played.append(z)
        return z

    def threat(self, y):
        if y is None:
            return None
        a, e = y, 0
        while not a % self.tag:
            a //= self.tag
            e += 1
        choices = []
        for part in self.parts:
            chosen = tuple(p for p in part if not a % p)
            for p in chosen:
                a //= p
            choices.append(chosen)
        occupied = [i for i, ch in enumerate(choices) if ch]
        if a != 1 or not occupied or e > self.k - len(occupied):
            return None
        if any(len(choices[i]) != 1 for i in occupied[1:]):
            return None
        i = min(occupied)
        missing = [j for j in range(self.k) if j not in occupied]
        if not missing:
            return choices if len(choices[i]) == 1 else None
        size = 2 ** max(0, max(missing) - i)
        if len({self.parts[i].index(p) // size for p in choices[i]}) > 1:
            return None
        return choices

    def opponent_pool(self):
        vals = set()
        for mask in range(1, 1 << self.k):
            sups = [i for i in range(self.k) if mask >> i & 1]
            for fs in self.projections(sups):
                p = prod(fs)
                vals.update(p * self.tag**i for i in range(self.k + 2))
                for a in self.parts[sups[0]]:
                    if a not in fs:
                        vals.update((p * a, self.tag * p * a))
                vals.update((3 * p, p**2))
        return [y for y in sorted(vals) if y <= self.n]

    def opponent(self):
        cand = self.rng.sample(self.samples, min(len(self.samples), 85))
        legal = [y for y in cand if all(t % y and y % t for t in self.played)]
        if not legal:
            self.neutral += 1
            return None
        if self.rng.randrange(3):
            yy = self.rng.choice(legal)
        else:
            def threat(y):
                return sum(not (prod(t) % y) for t in self.targets)
            yy = max(legal, key=threat)
        self.played.append(yy)
        self.exact += any(prod(t) == yy for t in self.targets)
        return yy

    def run(self):
        while True:
            p = self.root.step()
            if p is None:
                break
            self.exact += any(prod(t) == p for t in self.targets)
            y = self.opponent()
            report = self.threat(y)
            if report is not None:
                self.root.receive(report)
        scored = set(self.played) & {prod(t) for t in self.targets}
        assert len(scored) == self.exact
        return self.exact


class Node:
    def __init__(self, board, h, prefix):
        self.b, self.h, self.pre = board, h, frozenset(prefix)
        self.opened = self.ended = False
        self.in_prephase = True
        self.virgin = set(board.parts[h - 1]) if h else set()
        self.active = {}
        self.forced = None
        self.cells = []
        for m in range(1, 1 << max(0, h - 1)):
            sups = [i for i in range(h - 1) if m >> i & 1]
            i = sups[0]
            size = 2 ** (h - 1 - i)
            for fs in board.projections(sups[1:]):
                fix = self.pre | fs
                for s in range(0, len(board.parts[i]), size):
                    batch = board.parts[i][s:s+size]
                    ev = max(board.value(fix | {p}) for p in batch)
                    if ev:
                        key = (tuple(sorted(fix)), i, s // size)
                        self.cells.append((Fraction(ev, 4 ** i), key, fix, batch))
        self.cells.sort(key=lambda c: (c[0], c[1]))

    def step(self):
        b, h = self.b, self.h
        if self.ended:
            return None
        if not self.opened:
            self.opened = True
            if not h:
                self.ended = True
            root = b.set_carrier(self.pre, b.k - h)
            if root is not None or self.ended:
                return root
        while self.cells:
            _, key, fix, batch = self.cells.pop()
            choices = [p for p in batch if b.positive(fix | {p})]
            b.closed.add(key)
            if choices:
                z = b.set_carrier(fix | set(choices), len(fix) + 1)
                if z is not None:
                    return z
        self.in_prephase = False
        while True:
            if self.forced is not None:
                p = self.forced
                self.forced = None
            elif self.virgin:
                p = max(self.virgin, key=lambda q: b.value(self.pre | {q}))
                self.virgin.remove(p)
                if not b.positive(self.pre | {p}):
                    continue
                self.active[p] = Node(b, h - 1, self.pre | {p})
            elif self.active:
                p = next(iter(self.active))
            else:
                self.ended = True
                return None
            move = self.active[p].step()
            if self.active[p].ended:
                del self.active[p]
            if move is not None:
                return move

    def receive(self, choices):
        b, h = self.b, self.h
        if not h or self.ended:
            return
        if choices[h-1]:
            if len(choices[h-1]) != 1:
                return
            p = choices[h-1][0]
            if p in self.virgin:
                self.virgin.remove(p)
            elif p in self.active:
                self.forced = p
                self.active[p].receive(choices)
            return
        ids = [i for i in range(h - 1) if choices[i]]
        if not ids or not self.in_prephase:
            return
        i = ids[0]
        size = 2 ** (h - 1 - i)
        a = choices[i][0]
        fix = self.pre | {choices[j][0] for j in ids[1:]}
        key = (tuple(sorted(fix)), i, b.parts[i].index(a) // size)
        if key not in b.closed:
            b.forbidden.add(fix | {a})


if __name__ == "__main__":
    from sympy import nextprime

    def primes(a, w):
        ret = []
        for _ in range(w):
            a = int(nextprime(a))
            ret.append(a)
        return ret

    for widths in [(8, 4, 5), (8, 4, 3, 2)]:
        parts = [primes(1000 ** (5 ** i), w) for i, w in enumerate(widths)]
        top = prod(p[-1] for p in parts)
        for cut in (top, (top + prod(p[0] for p in parts)) // 2):
            s_choices = (2, 6, 30, parts[0][0], 2*parts[0][0], parts[-1][0], parts[1][0]*parts[0][0])
            runs = [Board(parts, cut, i) for i in range(16)]
            vals = [b.run() for b in runs]
            print(f"{widths}: {len(runs[0].targets)} targets; exact min/max {min(vals)}/{max(vals)};"
                  f" virtual captures {sum(b.virtual for b in runs)}; deliberately neutral turns {sum(b.neutral for b in runs)}")
            first = [Board(parts, cut, i, s) for i, s in enumerate(s_choices)]
            vals = [b.run() for b in first]
            print(f"Shortener-first {len(vals)} boards; tags {sorted({b.tag for b in first})}; exact min/max {min(vals)}/{max(vals)}")
