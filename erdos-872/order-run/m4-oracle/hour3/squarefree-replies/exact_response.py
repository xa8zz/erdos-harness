#!/usr/bin/env python3
"""Exact one-sided S best response, including isolated waiting moves, on small boards."""

import argparse
import csv
from functools import cache
import sys

from verify import Slow


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b


class Response:
    def __init__(self, n, B, policy, tie):
        g = Slow(n, B, policy, tie)
        self.g = g
        self.labels = g.labels
        where = {x: 1 << i for i, x in enumerate(g.labels)}
        self.ds = [sum(where[d] for d in g.ds[x]) for x in g.labels]
        self.us = [sum(where[y] for y in g.us[x]) for x in g.labels]
        self.ticket = [g.ticket.get(x, 0) for x in g.labels]
        self.full = (1 << len(self.labels)) - 1

    @cache
    def normalize(self, mask):
        kept = 0
        for i in bits(mask):
            if (self.ds[i] | self.us[i]) & mask:
                kept |= 1 << i
        return kept, (mask ^ kept).bit_count()

    @cache
    def p(self, mask):
        sign = self.g.sign
        up = {i: (self.us[i] & mask).bit_count() for i in bits(mask)}
        options = []
        for i in up:
            if not up[i]:
                ds = self.ds[i] & mask
                get = ds.bit_count()
                threat = sum(up[d] ** 2 for d in bits(ds))
                a, b = (get, threat) if self.g.cash else (threat, get)
                options.append((a, b, sign * i, i, ds | (1 << i), get + 1))
        _, _, _, i, closed, gain = max(options)
        return i, closed, gain

    def coupon(self, mask):
        return max(
            (sum(self.ticket[y] for y in bits(self.us[i] & mask)),
             (self.us[i] & mask).bit_count(), -self.g.sign * i, i)
            for i in bits(mask) if not self.ds[i] & mask
        )[-1]

    def s_moves(self, mask, pool):
        for i in bits(mask):
            if not self.ds[i] & mask:
                gone = (self.us[i] | (1 << i)) & mask
                kept, alone = self.normalize(mask ^ gone)
                yield i, kept, pool + alone
        if pool:
            yield -1, mask, pool - 1

    @cache
    def optimum(self, mask, pool, shortener):
        if not mask:
            return (pool + (not shortener)) // 2
        if not shortener:
            _, closed, gain = self.p(mask)
            kept, alone = self.normalize(mask ^ closed)
            return gain + self.optimum(kept, pool + alone, True)
        states = {(kept, left) for _, kept, left in self.s_moves(mask, pool)}
        return min(self.optimum(kept, left, False) for kept, left in states)

    def baseline(self, mask, pool, shortener):
        score = 0
        while mask:
            if shortener:
                i = self.coupon(mask)
                dead = (self.us[i] | (1 << i)) & mask
            else:
                _, dead, gain = self.p(mask)
                score += gain
            mask, alone = self.normalize(mask ^ dead)
            pool += alone
            shortener = not shortener
        return score + (pool + (not shortener)) // 2

    def run(self, starter):
        shortener = starter == "S"
        mask, pool = self.normalize(self.full)
        static = self.baseline(mask, pool, shortener)
        actual = self.optimum(mask, pool, shortener)
        first_P, prebank = 0, 0
        if not shortener and mask:
            i, dead, prebank = self.p(mask)
            first_P = self.labels[i]
            mask, alone = self.normalize(mask ^ dead)
            pool += alone
        picks = [] if not mask else [
            self.labels[i] if i >= 0 else "wait" for i, kept, left in self.s_moves(mask, pool)
            if self.optimum(kept, left, False) + prebank == actual
        ]
        first_coupon = self.labels[self.coupon(mask)] if mask else 0
        return static, actual, first_P, first_coupon, ":".join(map(str, picks)), self.optimum.cache_info().currsize


def check_reduction():
    visits = 0
    for n in (29, 41, 53, 61):
        for B in (2, 3):
            g = Response(n, B, "shield", "label")
            @cache
            def raw(mask, shortener):
                if not mask:
                    return 0
                if shortener:
                    return min(
                        raw(mask & ~(g.us[i] | (1 << i)), False)
                        for i in bits(mask) if not g.ds[i] & mask
                    )
                if any((g.ds[i] | g.us[i]) & mask for i in bits(mask)):
                    _, dead, gain = g.p(mask)
                else:
                    dead, gain = 1 << max(bits(mask)), 1
                return gain + raw(mask & ~dead, True)
            m, i = g.normalize(g.full)
            for s in (False, True):
                assert raw(g.full, s) == g.optimum(m, i, s)
            visits += raw.cache_info().currsize
            raw.cache_clear()
            g.optimum.cache_clear()
            g.normalize.cache_clear()
            g.p.cache_clear()
    print(f"Compressed optima matched uncompressed recursion in 16 starter cases ({visits:,} states)",
          file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sizes", default="50,75,100,125,150,175,200")
    ap.add_argument("--policy", choices=("shield", "cash"), default="shield")
    ap.add_argument("--check", action="store_true", help="check isolate compression against uncompressed recursion")
    cfg = ap.parse_args()
    if cfg.check:
        check_reduction()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("N", "B", "starter", "P_rule", "vertices", "coupon_score", "S_exact_response",
                     "first_P", "first_coupon_S", "optimal_first_S", "response_states"))
    for n in map(int, cfg.sizes.split(",")):
        for B in (2, 3):
            r = Response(n, B, cfg.policy, "label")
            for a in "PS":
                writer.writerow((n, B, a, cfg.policy, len(r.labels), *r.run(a)))
                sys.stdout.flush()
                r.optimum.cache_clear()
            r.normalize.cache_clear()
            r.p.cache_clear()


if __name__ == "__main__":
    main()
