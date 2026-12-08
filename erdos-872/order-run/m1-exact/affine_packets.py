"""Verify line ownership, packet tests, and one-proxy dyadic inheritance."""

from itertools import combinations
from math import comb
from random import Random


def system(q, sizes, seed):
    rng = Random(seed)
    lines = []
    for slope in range(q+1):
        k = sizes[slope%len(sizes)]
        for b in range(q):
            pts = ([b*q+y for y in range(q)] if slope==q else
                   [x*q+(slope*x+b)%q for x in range(q)])
            rng.shuffle(pts)
            packets = [tuple(pts[j:j+k]) for j in range(0,q-k+1,k)]
            lines.append((k,pts,packets))
    return lines


def checks(q, sizes, seed):
    lines=system(q,sizes,seed)
    owner = {}
    packets = {}
    for line,(k,pts,hs) in enumerate(lines):
        for a,b in combinations(sorted(pts),2):
            assert (a,b) not in owner
            owner[a,b]=line
        assert len(set(x for h in hs for x in h))==k*len(hs)
        for i,h in enumerate(hs):
            for a,b in combinations(sorted(h),2):
                assert (a,b) not in packets
                packets[a,b]=(line,i)
    assert len(owner)==comb(q*q,2)
    rng=Random(seed)
    trials=0
    for _ in range(6000):
        line=rng.randrange(len(lines))
        k,pts,hs=lines[line]
        if len(hs)<2:
            continue
        old=1<<rng.randrange((len(hs)).bit_length())
        new=1<<rng.randrange(old.bit_length())
        j=rng.randrange(len(hs))
        phase=j//new
        small=hs[phase*new:(phase+1)*new]
        large=hs[(j//old)*old:(j//old+1)*old]
        assert all(h in large for h in small)
        labels=[x for h in small for x in h]
        a,b=sorted(rng.sample(labels,2))
        assert owner[a,b]==line
        if (a,b) in packets:
            own,idx=packets[a,b]
            assert own==line and hs[idx] in small
        trials+=1
    return len(owner),len(packets),trials


if __name__=="__main__":
    for q in [7,13,23]:
        print("q =",q,"unique pairs, same-packet pairs, nested guard tests:",
              *checks(q,[2,3,4],872))
