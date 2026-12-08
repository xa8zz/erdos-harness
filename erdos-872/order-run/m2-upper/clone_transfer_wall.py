"""All label-symmetric static support prices fail at 5/8 on prime chains."""

from fractions import Fraction as F
from prime_chain_ceiling import exp_lower
from target_renewal import ceil_fraction, ceil_power


def certificate(m=256):
    scale = 10**8
    points = [F(j, m)**8/2 for j in range(m+1)]
    two = ceil_power(F(1, 2), 3, 8, 10**10)-F(1,10**10)
    mass = [F(8,3)*two*(F(j+1, m)**3-F(j,m)**3)/(1-points[j]) for j in range(m)]
    step = 10000
    losses = []
    for i in range(m):
        u = points[i+1]
        row = []
        for j, v in enumerate(points[1:]):
            cap = int(1/(u*(1-points[j])))
            r = u*v
            y, z = r/(1-u), r/(1-r)
            loss = 5*r/4 + y + F(9,4)*(y*y+z*z)
            row.append((cap, ceil_fraction(step*loss)))
        losses.append(row)
    signs = {l: (scale*exp_lower(F(l,step))).__floor__() for row in losses for _,l in row}
    mat = [[(mass[j]*cap*signs[l]/(cap+1)).__floor__()
            for j,(cap,l) in enumerate(row)] for row in losses]
    f = [scale]*m
    for _ in range(5):
        ff = [sum(a*b for a,b in zip(row,f)) for row in mat]
        hi = max(ff)
        f = [x*scale//hi for x in ff]
    assert min(f) > 0
    ratio = min(F(sum(x*y for x,y in zip(row, f)), scale*v) for row,v in zip(mat,f))
    assert ratio > 2
    return ratio


if __name__ == "__main__":
    r = certificate()
    print(f"Universal static clone wall at 5/8: 256-cell lower transfer min Kf/f = {r} = {float(r):.9f} > 2")
