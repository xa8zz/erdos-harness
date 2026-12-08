#!/usr/bin/env python3
"""Build exact squarefree integer boards and launch the C++ thermograph DP."""
import argparse
from collections import defaultdict
from itertools import permutations, product
import json
import subprocess
import time

from root import build, subset_labels


COLUMNS = (
    'N,B,size,core_size,pendant,depth,mean,temperature,child_temperature_bound,'
    'max_frozen_arm,states,calls,segments,seconds'
).split(',')


def descriptor(n, b, compress=True, low_swaps=True, primes=None):
    if n>10_000_000 and primes is None:
        from primecount import build_large
        values, low, high, _, pendant = build_large(n,b)
    else:
        values, low, high, _, pendant = build(n, b, primes)
    all_primes = low+high
    labels = subset_labels(values, all_primes)
    low_mask = (1 << len(low))-1
    core = sorted(x for x, y in zip(values, labels) if y & ~low_mask == 0)
    by_fiber = defaultdict(list)
    for x, y in zip(values, labels):
        h = y & ~low_mask
        if h:
            by_fiber[high[h.bit_length()-1-len(low)]].append(x)
    by_neighborhood = defaultdict(list)
    for p, xs in sorted(by_fiber.items()):
        by_neighborhood[tuple(sorted(x//p for x in xs))].append(p)

    order = core[:]
    groups = []
    for cofactors, ps in sorted(by_neighborhood.items()):
        if compress:
            groups.append((len(order), len(cofactors), len(ps)))
        for p in ps:
            order.extend(p*x for x in cofactors)
    assert sorted(order) == values
    index = {p: i for i, p in enumerate(order)}

    swaps = []
    if low_swaps:
        parts = []
        # A generator transposition qualifies iff it preserves all monomials.
        for p in low:
            assigned = False
            for part in parts:
                q = part[0]
                def image(x):
                    bp, bq = x%p==0, x%q==0
                    return x//p*q if bp and not bq else x//q*p if bq and not bp else x
                if all(image(x) in index for x in order):
                    part.append(p)
                    assigned = True
                    break
            if not assigned:
                parts.append([p])
        nonsingle = [part for part in parts if len(part)>1]
        space = 1
        for part in nonsingle:
            for x in range(2, len(part)+1):
                space *= x
        # Retain only whole cheap symmetry classes; all fibers remain compressed.
        if space > 24:
            nonsingle = [part for part in nonsingle if len(part)==2][:4]
        for choices in product(*(list(permutations(part)) for part in nonsingle)):
            if not choices or all(tuple(part)==perm for part, perm in zip(nonsingle, choices)):
                continue
            exchange = dict((p,q) for part, perm in zip(nonsingle, choices) for p,q in zip(part,perm))
            mapping = []
            for x in order:
                img = x
                for p,q in exchange.items():
                    if x%p==0:
                        img=img//p*q
                mapping.append(index[img])
            assert sorted(mapping)==list(range(len(order)))
            swaps.append(mapping)
    depth = max(max(x.bit_count() for x in labels), int(bool(pendant)))
    rows = [[len(order), pendant, depth, len(groups), len(swaps)], order, *groups, *swaps]
    return '\n'.join(' '.join(map(str,row)) for row in rows)+'\n'


def evaluate(exe, n, b, compress=True, low_swaps=True, primes=None):
    data = descriptor(n,b,compress,low_swaps,primes)
    start = time.monotonic()
    result = subprocess.run([exe], input=data, text=True, stdout=subprocess.PIPE, check=True)
    return dict(zip(COLUMNS,[str(n),str(b),*result.stdout.strip().split(','),f'{time.monotonic()-start:.6f}'],strict=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('solver')
    parser.add_argument('n',type=int)
    parser.add_argument('b',type=int)
    parser.add_argument('--raw',action='store_true')
    parser.add_argument('--no-swaps',action='store_true')
    parser.add_argument('--descriptor',action='store_true')
    args=parser.parse_args()
    if args.descriptor:
        print(descriptor(args.n,args.b,not args.raw,not args.no_swaps),end='')
    else:
        print(json.dumps(evaluate(args.solver,args.n,args.b,not args.raw,not args.no_swaps)))
