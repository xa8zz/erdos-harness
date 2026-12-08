from fractions import Fraction as Q


def cut(poly, a, b, c):
    out = []
    for x, y in zip(poly, (*poly[1:], poly[0])):
        vx = a*x[0] + b*x[1] - c
        vy = a*y[0] + b*y[1] - c
        if vx <= 0 and (not out or out[-1] != x):
            out.append(x)
        if vx*vy < 0:
            z = tuple((vx*v-vy*u)/(vx-vy) for u, v in zip(x, y))
            if not out or out[-1] != z:
                out.append(z)
    if out and out[0] == out[-1]:
        out.pop()
    return out


def solid(poly):
    return len(poly) >= 3 and sum(
        a[0]*b[1]-a[1]*b[0]
        for a,b in zip(poly, (*poly[1:], poly[0]))
    ) != 0


def check():
    unit = Q(1)
    tenth = Q(1, 10)
    half = Q(1, 2)
    poly = [(Q(0), Q(0)), (unit, Q(0)), (unit, unit), (Q(0), unit)]
    for a, b, c in ((0, -1, -tenth), (-1, 1, 0), (1, 1, half),
                    (-1, -1, -Q(6, 25))):
        poly = cut(poly, a, b, c)
    cells = [(poly, 0, 0)]
    for k in range(1, 10):
        for l in range(1, 11-k):
            nxt = []
            for poly, n, m in cells:
                small = cut(poly, k, l, unit)
                large = cut(poly, -k, -l, -unit)
                if solid(small):
                    nxt.append((small, max(n,k*l), max(m,(k-1)*(l-1))))
                if solid(large):
                    nxt.append((large, n, m))
            cells = nxt
    count = 0
    for poly, n, m in cells:
        if m == 0:
            continue
        z = min(4*h*b for h,b in poly)
        assert z*n*(7-3*z*m) >= 4, (poly,n,m,z)
        count += 1
    print(f"{len(cells)} full-dimensional cells, {count} tested")


if __name__ == "__main__":
    check()
