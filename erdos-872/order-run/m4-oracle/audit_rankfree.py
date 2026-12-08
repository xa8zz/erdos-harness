"""Check counterfactual legal replies to the rank-free strategy at commit 8ff91ce."""
from collections import Counter
from copy import deepcopy
from importlib.util import spec_from_file_location, module_from_spec
from itertools import combinations
from math import prod
from random import Random
import sys

spec=spec_from_file_location("rankfree",sys.argv[1])
src=module_from_spec(spec)
spec.loader.exec_module(src)
stats=Counter()


def attack_pool(b):
    ys=set()
    for suffix in b.at_suffix:
        node=src.Node(b,suffix)
        carriers=[(suffix,b.k-len(suffix))]
        carriers += [(tuple(ps)+key[0]+suffix,b.k-len(key[0])-len(suffix)-1)
                     for key,ps in node.cells.items()]
        for ps,t in carriers:
            for k in range(len(ps)+1):
                for s in combinations(ps,k):
                    m=prod(s)
                    for a in range(t+1):
                        y=m*b.tag**a
                        if 1<y<=b.n:ys.add(y)
    return sorted(ys)


def test(b,steps,fan,seed):
    rng=Random(seed);pool=attack_pool(b) if b.n>500 else range(2,b.n+1)
    targets={prod(t) for t in b.targets}
    if b.first is not None:b.root.receive(b.decode(b.first))
    for j in range(steps):
        if b.root.step() is None:break
        replies=[y for y in pool if b.legal(y)]
        stats["legal_options"]+=len(replies)
        if len(replies)>fan:replies=rng.sample(replies,fan)
        for y in replies:
            branch=deepcopy(b)
            branch.played.append(y)
            branch.root.receive(branch.decode(y))
            while (v:=branch.root.step()) is not None:
                assert v%y and y%v,("unrouted attack",y,v)
                assert all(v%old and old%v for old in branch.played[:-1]),(y,v)
                stats["checked_future_moves"]+=1
            assert len(set(branch.played))==len(branch.played)
            stats["future_exact"]+=len(targets&set(branch.played))
            stats["counterfactuals"]+=1
        if replies and j%3!=0:
            y=max(replies,key=lambda u:sum(v%u==0 for v in targets)) if j%3==1 else rng.choice(replies)
            b.played.append(y);b.root.receive(b.decode(y))
        stats["prefixes"]+=1


for i,b in enumerate(src.small_boards()):
    if i%18 in [0,1]:test(b,7,500,120+i)
print("dense",dict(stats),flush=True)
for i,b in enumerate(src.variable_boards()):
    if i>=3:break
    test(b,12,5,872+i)
print("dense + rank-ambiguous sparse",dict(stats))
