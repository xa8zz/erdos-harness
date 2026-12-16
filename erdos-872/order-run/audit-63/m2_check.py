import gzip
import hashlib
import json
import sys
from fractions import Fraction as F
from math import factorial
from pathlib import Path


Q = 10**12
N = 4662
EXPECTED_LOW = "e57d3ecedcf7439a93bf51ab513559f48eef5a8b6d843703a76b88769b8088d7"
BASE = F(60115506255267880925256328549, 30068959851997238000000000000)
REFINED = F(13457427570007428899886731596721, 6733334164840202402000000000000)


def up(a, b):
    return -(-a // b)


def root_floor(n, k):
    x = 1 << up(n.bit_length(), k)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            assert x**k <= n < (x + 1)**k
            return x
        x = y


def unrestricted_moment(m=65536, end=9):
    scale = 10**17
    n = (end - 1) * m
    glo = [scale] * (n+1)
    ghi = glo.copy()
    for j in range(m, n):
        glo[j+1] = glo[j] + glo[j-m] // (j+1)
        ghi[j+1] = ghi[j] + up(ghi[j+1-m], j)
    hband = F(1, factorial(end+1))
    hlo = F(glo[-1], end*scale)-hband
    hhi = F(ghi[-1], end*scale)+hband
    p = [root_floor((j+2*m)**9 * scale**10 // m**9, 10)
         for j in range(n+1)]
    low = high = 0
    for j in range(n):
        olo = glo[j]*m // (j+m+1)
        ohi = up(ghi[j+1]*m, j+m)
        low += olo * max(0, p[j+1]-p[j]-1)
        high += ohi * (p[j+1]-p[j]+1)
    tail = hband * F(end+2, end+1)
    blo = F(10*low, 9*scale**2) - hhi*F(10*(p[-1]+1), 9*scale) - tail
    bhi = F(10*high, 9*scale**2) - hlo*F(10*p[-1], 9*scale) + tail
    assert blo <= bhi < -1
    moment = (blo/(1+blo), bhi/(1+bhi))
    assert moment[1] < 21
    print("independent M(9/10) exact:", *moment)
    print("independent M(9/10) at 10^-12 (outward):",
          moment[0].numerator * Q // moment[0].denominator,
          up(moment[1].numerator * Q, moment[1].denominator))
    return moment


def slotted(i, denom):
    return F(i, denom), F(i+1, denom)


def intersect(a, b):
    return a is None and b is None or (
        a is not None and b is not None and max(a[0],b[0]) < min(a[1],b[1])
    )


def route(fresh):
    q = fresh/"quotient_chart"
    load = lambda name: json.loads((q/name).read_text())
    base, fine, tail = map(load, ["v2/highrows-v2.json", "v3/highrows-v3-prime-fine.json",
                                  "tail3/rank-ge5-rows.json"])
    old = tuple(map(int,(q/"v2/tail-combined.out").read_text().split()))
    assert tuple(fine["tail"]) == old == (1,227,10648227,147110646,318944317,439831958)
    assert tail["denominator"] == base["Q"] == Q
    newer = [sum(v) for v in zip(*(tail[k] for k in ("exact5","exact6","exact7","at_least8")))]
    assert newer == tail["rows"] and tail["sum_numerator"] == sum(newer)
    cuts = [F(i,144) for i in (0,1,3,6,12,24,40,60,72)]
    source = {}
    for index, (kind,i,*r) in enumerate(base["profiles"]):
        if kind == "high":
            bounds = (slotted(i,12),)
        elif kind == "dimer":
            bounds = (slotted(i,12),slotted(r[0],9))
        else:
            assert kind == "prime"
            bounds = ((cuts[i],cuts[i+1]),slotted(r[0]-1,6) if r[0] else None)
        source.setdefault(kind, []).append((index,bounds))
    target = [("high",(slotted(i,12),)) for i in range(6)]
    target += [("dimer",(slotted(i,96),slotted(j,96))) for i in range(48) for j in range(32)]
    target += [("prime",(slotted(i,480),slotted(j-1,24) if j else None))
               for i in range(240) for j in range(13)]
    assert len(target) == N
    finer = [tuple(map(F,b)) for b in fine["bounds"]]
    assert set(finer) == {(F(i,48),F(i+1,48),lo,hi) for i in range(24)
                          for lo,hi in [slotted(0,24),(F(1,24),F(1,6))]}
    orig, upgraded = [[] for i in old], [[] for i in old]
    for kind, ranges in target:
        ids = [k for k,b in source[kind] if all(intersect(x,y) for x,y in zip(ranges,b))]
        fine_ids = []
        if kind == "prime" and ranges[1] and ranges[1][1] <= F(1,6):
            fine_ids = [k for k,(a,b,c,d) in enumerate(finer)
                        if intersect(ranges[0],(a,b)) and intersect(ranges[1],(c,d))]
            assert fine_ids
        for i in range(6):
            val = max(base["composite_rows"][i][k] for k in ids)
            assert val >= old[i]
            orig[i].append(val)
            val -= old[i]
            if fine_ids:
                alt = max(fine["rank3"][i][k]+fine["rank4"][i][k] for k in fine_ids)
                assert alt >= 0
                assert alt+old[i] == max(fine["upper"][i][k] for k in fine_ids)
                val = min(val,alt)
            upgraded[i].append(val+min(old[i],newer[i]))
    for label,m in (("v2",orig),("refined",upgraded)):
        d = hashlib.sha256("".join(" ".join(map(str,row))+"\n" for row in m).encode()).hexdigest()
        print(label,"expanded high-row SHA-256:",d)
    return orig, upgraded


def load_low(cache):
    h = hashlib.sha256()
    rows = []
    with gzip.open(cache,"rb") as f:
        stamp = json.loads(f.readline())
        assert stamp[:13] == ["3/5",5760,240,6,12,32,48,7,2,False,2,True,False]
        assert len(stamp) == 14
        for _ in range(6):
            assert len(f.readline().split()) == N
        for line in f:
            h.update(line)
            vals = list(map(int,line.split()))
            assert len(vals) == N and min(vals) >= 0
            rows.append([(j,x) for j,x in enumerate(vals) if x])
    assert len(rows) == 4656 and sum(map(len,rows)) == 1534440 and h.hexdigest() == EXPECTED_LOW
    print("low-row SHA-256:",h.hexdigest(),"rows:",len(rows),"nonzero:",sum(map(len,rows)))
    return rows


def apply(rows, w):
    return [sum(x*w[j] for j,x in row) for row in rows]


def witness(rows):
    w = [10**30] * N
    for _ in range(28):
        y = apply(rows,w)
        my = max(y)
        w = [max(1, x*10**30//my) for x in y]
    return w


def audit(root, output):
    fresh = output/"tree/m2-upper"
    for d,files in [
        ("v2", ["highrows-v2.json","highrows-original.json","highrows-factorized.json",
                "highrows-refined.json","highrows-two.json","tail-combined.out",
                "tail-extended.out","tail-extended.log","tail-direct-8-720-120-60-24000-7.out",
                "tail-direct-11-1440-240-120-24000-10.out",
                "rank5-direct-20-10-10.json","rank6-direct-14-8-7.json"]),
        ("v3", ["highrows-v3-prime-fine.json"]), ("tail3", ["rank-ge5-rows.json"])
    ]:
        for name in files:
            r = Path("quotient_chart")/d/name
            a = (fresh/r).read_bytes()
            pinned = (root/r).read_bytes()
            normal = lambda b: b"\n".join(line.rstrip(b" ") for line in b.split(b"\n"))
            if a != pinned:
                assert r.suffix in (".out",".log") and normal(a) == pinned, (r,"regeneration differs")
            print(hashlib.sha256(a).hexdigest(),r,
                  "(trailing spaces only)" if a != pinned else "(byte-identical)")
    low = load_low(output/"low.gz")
    matrices = [[[(j,x) for j,x in enumerate(row) if x] for row in high]+low
                for high in route(fresh)]
    wp = (root/"three-fifths-witness.json").read_bytes()
    print(hashlib.sha256(wp).hexdigest(), "three-fifths-witness.json (input)")
    w = json.loads(wp)
    assert [w[k] for k in ("c","grid","bins","memory","dimer_bins","dimer_types","degree","low_digest")] \
           == ["3/5",5760,240,12,32,48,7,EXPECTED_LOW]
    assert len(w["weights"]) == N and all(type(x) is int and x>0 for x in w["weights"])
    for label, matrix, weight, val in [
        ("v2", matrices[0], witness(matrices[0]), BASE),
        ("refined", matrices[1], w["weights"], REFINED)
    ]:
        ratios = [F(x,Q*y) for x,y in zip(apply(matrix,weight),weight)]
        r = max(ratios)
        assert r == val < 2
        print(label, "exact ratio", r, "maximizing rows", [i for i,a in enumerate(ratios) if a==r])
    assert witness(matrices[1]) == w["weights"]
    assert F(w["ratio"]) == REFINED
    lhs = 21**7 * REFINED.numerator**23993
    rhs = 2**24000 * REFINED.denominator**23993
    assert lhs < rhs
    theta = F(7,24000)
    c = (1-theta)*F(3,5) + theta*F(9,10)
    assert c == F(48007,80000)
    print("exact Holder slack floor at 10^-15:", 10**15*(rhs-lhs)//rhs)
    print("exact Holder exponent:", c)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        audit(*map(Path,sys.argv[1:]))
    else:
        assert len(sys.argv)==1
    _, upper = unrestricted_moment()
    assert upper < F(523,25)
    assert 523 * REFINED.numerator**3420 < 25 * 2**3421 * REFINED.denominator**3420
    improved = (3420*F(3,5)+F(9,10))/3421
    assert improved == F(20529,34210) > F(48007,80000)
    print("additional same-word interpolation:", improved)
