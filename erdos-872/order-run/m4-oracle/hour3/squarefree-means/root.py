#!/usr/bin/env python3
"""Exact one-root reduction and squarefree board construction."""
from bisect import bisect_right
from collections import Counter
from functools import cache
from math import isqrt
import argparse
import json


@cache
def primes_through(n):
    flags = bytearray(b'\1') * (n + 1)
    if n >= 1:
        flags[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p:n+1:p] = b'\0' * ((n-p*p)//p+1)
    return tuple(p for p in range(2, n+1) if flags[p])


def build(n, b, primes=None):
    if n < 1:
        raise ValueError("N must be positive")
    if primes is None:
        primes = primes_through(n)
    allowed = primes[bisect_right(primes, b):bisect_right(primes, n)]
    if not allowed:
        return [1], (), (), Counter(), 0
    cap = n // allowed[0]
    interacting = allowed[:bisect_right(allowed, cap)]
    if len(interacting)<2:
        interacting = ()
    pendant = len(allowed) - len(interacting)
    low = interacting[:bisect_right(interacting, isqrt(n))]
    high = interacting[len(low):]
    values = [1]
    def gen(last, value):
        for i in range(last, len(interacting)):
            p = interacting[i]
            if value*p > n:
                break
            values.append(value*p)
            gen(i+1, value*p)
    gen(0, 1)
    values.sort()
    fibers = Counter(tuple(x//p for x in values if x%p==0) for p in high)
    return values, low, high, fibers, pendant


def subset_labels(vertices, primes):
    labels = []
    for x in vertices:
        s = 0
        for j, p in enumerate(primes):
            if x % p == 0:
                s |= 1 << j
                x //= p
            if x == 1:
                break
        if x != 1:
            raise ValueError("missing prime label")
        labels.append(s)
    return labels


def profile(n, b, primes=None):
    values, low, high, fibers, pendant = build(n, b, primes)
    labels = subset_labels(values, low + high)
    return dict(N=n, B=b, size=len(values)+pendant,
                depth=max(max(x.bit_count() for x in labels), int(bool(pendant))), core_size=len(values), pendant=pendant,
                low_labels=len(low), high_labels=len(high),
                fiber_groups=len(fibers))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('n', type=int)
    parser.add_argument('b', type=int)
    args = parser.parse_args()
    print(json.dumps(profile(args.n, args.b)))
