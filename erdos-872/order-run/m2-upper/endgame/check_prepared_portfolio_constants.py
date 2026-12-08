from fractions import Fraction as F
from itertools import combinations


rho, eps, L = F(1, 100000), F(1, 1000000), 20
width = F(1, 10**13)
axes = [F(291, 1000)+F(k, 10**11) for k in (1, 2, 4, 8)]
t0 = F(602, 1000)
lo = []
hi = []
pads = []
for a, b in combinations(axes, 2):
    pad_min = t0-a-b-2*width
    pad_max = t0+width-a-b
    pads.append((pad_min-width, pad_max+width))
    lo.append(a*b*pad_min)
    hi.append((a+width)*(b+width)*pad_max)
for i, j in combinations(sorted(pads), 2):
    assert i[1] < j[0]
assert min(x for x, y in pads) > F(11, 1000)
assert max(y for x, y in pads) < F(28, 1000)
assert max(hi)/min(lo) < 1+rho/10
assert max(y for x, y in pads)/min(x for x, y in pads) < 1+rho/10
assert 1/(1-eps) < 1+rho
lower = (1-eps)*F(245, 6)/(1+rho)
upper = (1+rho)*(F(449, 11)+F(306, 2**L))
assert lower-upper > F(13, 1000)
print("compiled stripes: epsilon, spacing, stock tolerance:", eps, L, rho)
print("static minus adaptive per sum M_s/s exceeds 13/1000:", lower-upper)
