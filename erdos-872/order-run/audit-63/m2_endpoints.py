from fractions import Fraction as F
from itertools import combinations
from math import lcm


def pair_budget_polygon():
    counts = [(i,j) for i in range(1,10) for j in range(1,11-i)]
    domain = [(F(0),F(1,10)), (F(1),F(0)), (-F(1),F(1,2)), (-F(1),F(6,25))]
    lines = set(domain + [(-F(i,j),F(1,j)) for i,j in counts])
    y = lambda line, x: line[0]*x+line[1]
    l,r = F(3,25),F(2,5)
    points = sorted({l,r} | {
        t for (a,b),(c,d) in combinations(lines,2) if a!=c
        and l<(t:=(d-b)/(a-c))<r
    })
    signatures = {}
    trapezoids = 0
    for x0,x1 in zip(points,points[1:]):
        h = (x0+x1)/2
        ordered = sorted(lines,key=lambda line:y(line,h))
        for bottom,top in zip(ordered,ordered[1:]):
            b = (y(bottom,h)+y(top,h))/2
            if not (F(1,10)<b<h and F(6,25)<b+h<F(1,2)):
                continue
            sig = tuple((i,j) for i,j in counts if i*h+j*b<1)
            assert sig and all(i*h+j*b != 1 for i,j in counts)
            z = min(4*x*y(line,x) for x in (x0,x1) for line in (bottom,top))
            signatures[sig] = min(signatures.get(sig,z),z)
            trapezoids += 1
    vals = []
    for sig,z in signatures.items():
        n = max(i*j for i,j in sig)
        m = max((i-1)*(j-1) for i,j in sig)
        vals.append(z*n*(7-3*z*m))
    assert len(vals)==65 and min(vals)==F(2608,625)
    print(len(points)-1,"vertical strips;",trapezoids,"trapezoids;",
          len(vals),"count-signature cells; min",min(vals))


def dimer_tiles(m=96):
    count = 0
    for i in range(m//3):
        for a in range(m//2):
            v0,v1 = 6*i,6*i+6
            lines = [(0,12*(a+1)),(0,6*m),(-4,12*m),(0,12*a),(-1,6*m)]
            for (q,b),(r,d) in combinations(lines,2):
                if q!=r:
                    v=F(d-b,q-r)
                    if v0<v<v1:
                        assert v.denominator==1
            def span(v):
                u=F(v,6*m)
                return max(F(a,m),(1-u)/2),min(F(a+1,m),F(1,2),1-2*u)
            positive = False
            for v in [F(j,2) for j in range(2*v0,2*v1+1)]:
                lo,hi=span(v)
                if lo>=hi:
                    continue
                positive = True
                d=lambda x: m*m*x*(1-F(v,6*m)-x)
                assert m>=2*a+2
                lower=(a+1)*(m-i-a-2)
                upper=a*(m-i-a) if 2*a>=m-i else F((m-i)**2,4)
                assert 0<lower<=d(hi)<=d(lo)<=upper
            if positive:
                assert max(1,(m-i-2)//2)<=a<=min(m//2-1,m-2*i-1)
                assert 2*(a+1)+i+1>=m
                count+=1
    grid=lcm(4*240*2*2*12,6*32,2*48,2*6,8)
    assert grid==46080 and 5760*grid==265420800
    assert grid%(2*240*2*2*12*2)==0
    assert all(grid%k==0 for k in [2*48,6*32,2*6,8])
    print(count,"intersecting dimer tiles at",m,"; pinned coordinate denominator",5760*grid)


if __name__ == "__main__":
    pair_budget_polygon()
    dimer_tiles()
