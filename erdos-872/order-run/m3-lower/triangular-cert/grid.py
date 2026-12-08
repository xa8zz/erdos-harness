import sys

q, q2, q3, numer, denom = (
    map(int, sys.argv[1:]) if len(sys.argv)>1 else (64, 32, 16, 49, 100)
)
Q = 2*q
S = 10**9
P = 10**12


def floor_root(test, maximum):
    lo, hi = 0, maximum
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if test(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


lower, upper, plower, pupper = [], [], [], []
for j in range(Q + 1):
    vden = denom**2 * Q**3
    vnum = (numer * S)**2 * j**3
    x = floor_root(lambda a: a*a*vden <= vnum, S // 2)
    lower.append(x)
    upper.append(x + (x*x*vden != vnum))
    wden = denom**14 * Q**21
    wnum = P**40 * numer**14 * j**21
    w = floor_root(lambda a: a**40*wden <= wnum, P)
    plower.append(w)
    pupper.append(w + (w**40*wden != wnum))
assert S*numer%denom==0 and Q%q2==0 and Q%q3==0 and q%q2==0 and q2%q3==0
print(f"constexpr I Orbit={S}, PayPrice={P}, Top={S*numer//denom};")
print(f"constexpr I Grid={Q}, q={q}, q2={q2}, q3={q3};")
for name, xs in (("L", lower), ("H", upper), ("PL", plower), ("PH", pupper)):
    print(f"constexpr I {name}[Grid+1]={{" + ",".join(map(str, xs)) + "};")
