"""Replay C++ traces under independent Python legality, selector and scheduling rules."""

import argparse
import functools
import itertools
import math
import subprocess


def check(binary, n, pro, short):
    cmd = subprocess.run([binary, str(n), pro, short, "trace"], text=True, capture_output=True, check=True)
    turns = [int(line.split()[1]) for line in cmd.stderr.splitlines()]
    factors = []
    for x in range(n + 1):
        y, fs = x, []
        for p in range(2, x + 1):
            while y > 1 and y % p == 0:
                fs.append(p)
                y //= p
        factors.append(fs)
    U = set(range(2, n + 1))
    ds = {x: {d for d in range(2, x) if x % d == 0} for x in U}

    @functools.cache
    def roots(q):
        rs = []
        for t in range(2, q + 1):
            if t * factors[t][0] > q and not any(t % r == 0 for r in rs):
                rs.append(t)
        return rs

    live, marked, active_path = U.copy(), set(), []
    pres = short.startswith(("presweep_", "pretop_"))
    done, deferred, pro_moves = set(), set(), []
    nested = pro == "nested"
    k = int(pro[-1]) if pro.startswith("fan") else 0
    r = 32 if nested else 2**k - 2
    base = 2 if nested else r + 2
    family = {t for t in U if t > n // 2 and
              (len(ds[t]) <= r if nested else len(factors[t]) == k)}
    score = 0
    bank_before = 0

    def degree(x, possibles):
        return sum(x != y and (x % y == 0 or y % x == 0) for y in possibles)

    def expected_sweep(node, path):
        local = {x for x in live if x % node == 0}
        if not local:
            return set()
        if pres and node not in done and (node == 1 or short.startswith("presweep_")):
            q = n//node
            _,a,b = short.split("_")
            pset = {p for p in range(2,q+1) if len(factors[p]) == 1 and
                    int(a)-1e-14 <= 100*math.log(p)/math.log(q) <= int(b)+1e-14}
            lg = {p for p in pset if p*node in live}
            children = [node*t for t in roots(q)]
            if lg:
                h = {p:0.0 for p in lg}
                for t in roots(q):
                    fs = factors[t]
                    if t*node not in live or len(fs)<2 or len(set(fs))!=len(fs) or not set(fs)<=pset:
                        continue
                    E = [p for p in fs if not any(x%(node*p)==0 for x in pro_moves)]
                    u = lambda p:math.log(p)/math.log(q)
                    w = (q//t)/math.log(2*(q//t))**.431
                    price = w/((1+u(min(fs)))*(1+sum(map(u,fs))-u(min(fs)))) if len(E)==len(fs) else w/(1+sum(map(u,E)))
                    for p in lg & set(fs):
                        h[p] += price
                m = max(h.values())
                return {node*min(p for p in lg if abs(h[p]-m)<1e-13)}
            done.add(node)
            deferred.update(z for z in children if any(x%z==0 for x in pro_moves))
            path = []
        if node != 1 and short == "rootlocal":
            return {min(local, key=lambda x: (-degree(x, local), x))}
        if path and path[0] not in deferred:
            result = expected_sweep(path[0], path[1:])
            if result:
                return result
        children = [node * r for r in roots(n // node) if node*r not in deferred]
        for z in children:
            if z in live:
                return {z}
        for z in children:
            if any(t % z == 0 for t in local):
                return expected_sweep(z, [])
        d = max(degree(z, local) for z in local)
        options = {z for z in local if degree(z, local) == d}
        return options if node == 1 else {min(options)}

    def weights():
        return {t: (base**(r-len(ds[t]-marked)) if nested else base**len(ds[t] & marked))
                for t in family & live}

    for i, x in enumerate(turns):
        assert x in live, (n, pro, short, i, x, "legality")
        f = family & live
        w = weights()
        if i % 2 == 0:
            pro_moves.append(x)
            bank_before = score + sum(w.values())
            if f and (nested or k):
                assert x in f
                pool = f
                extra = set()
                while True:
                    stars = {d: sum(w[t] for t in pool if d in ds[t])
                             for d in set.union(*(ds[t] for t in pool)) - marked - extra}
                    if not stars:
                        break
                    v = min(stars, key=lambda d: (-stars[d], d))
                    assert v in ds[x], (n, pro, short, i, x, v, "max star")
                    extra.add(v)
                    pool = {t for t in pool if v in ds[t]}
                    if not nested:
                        for d in set.union(*(ds[t] for t in pool)) - marked:
                            h = sum(w[t] for t in pool if d in ds[t])
                            if (r+1) * h > r * stars[v]:
                                assert d in ds[x], (n, i, x, d, "heavy slot")
                        break
                marked |= ds[x]
            if pro.startswith("burn"):
                upper = {t for t in live if t > n//2}
                up = {d: sum(t != d and t % d == 0 for t in live) for d in live}
                def energy(t):
                    weights = [up[d] for d in ds[t] & live]
                    return sum(z*z if pro == "burnsq" else int(1024*math.sqrt(z)) if pro == "burnsqrt"
                               else z for z in weights)
                if upper and max(energy(t) for t in upper) > 0:
                    assert x == max(upper,key=lambda t:(energy(t),t))
            node = 1
            active_path = []
            while True:
                child = next((node*t for t in roots(n//node) if x % (node*t) == 0), 0)
                if not child or child in live:
                    break
                active_path.append(child)
                node = child
        elif short in ("root", "rootlocal") or pres:
            assert x in expected_sweep(1, active_path), (n, pro, short, i, x, "sweep")
        elif short == "maxdeg":
            assert degree(x, live) == max(degree(z, live) for z in live)
        elif short == "prime":
            primes = [z for z in live if len(factors[z]) == 1]
            assert x == min(primes or live)
        elif short == "divkill":
            up = {z: sum(y != z and y % z == 0 for y in live) for z in live}
            assert up[x] == max(up.values())
            if up[x] == 0:
                assert degree(x, live) == max(degree(z, live) for z in live)
        elif short in ("topkill", "rare"):
            scores = {d: sum((4096//(1+len(ds[t])) if short == "rare" else 1)
                             for t in live if t > n//2 and d in ds[t]) for d in live}
            best = max(scores.values())
            if best:
                assert x == min(d for d in live if scores[d] == best)
            else:
                assert degree(x, live) == max(degree(z, live) for z in live)
        if x in f:
            score += base**r
        live = {y for y in live if y % x and x % y}
        if (k or nested) and (i % 2 or not live):
            assert score + sum(weights().values()) >= bank_before, (n, pro, short, i, "bank")
    assert not live and len(turns) == int(cmd.stdout.splitlines()[-1].split(",")[3])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    args = parser.parse_args()
    runs = list(itertools.product((17, 45, 100, 160), ("fan2", "fan3", "fan4", "nested", "burn"),
                                  ("root", "rootlocal", "maxdeg", "divkill", "prime")))
    runs += list(itertools.product((45,100), ("burn", "burnsq", "burnsqrt"), ("topkill", "rare")))
    runs += list(itertools.product((45,100,255), ("burnsq", "fan3"),
                                   ("presweep_1_49","presweep_15_40","pretop_1_49")))
    runs += [(512,"fan2","presweep_1_49"),(1000,"fan2","presweep_1_49")]
    for case in runs:
        check(args.binary, *case)
    print(f"{len(runs)} independent trace replays checked (legality, maximality, selector, reply, bank)")
