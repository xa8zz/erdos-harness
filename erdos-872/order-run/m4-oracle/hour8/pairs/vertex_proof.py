from fractions import Fraction as F
from itertools import combinations
from functools import cmp_to_key


domain=[(0,-1,-F(1,10)),(-1,1,0),(1,1,F(1,2)),(-1,-1,-F(6,25))]
counts=[(i,j,1) for i in range(1,10) for j in range(1,11-i)]
lines=domain+counts


def diff(L,x,y):return L[0]*x+L[1]*y-L[2]
def inside(x,y):return all(diff(L,x,y)<=0 for L in domain)
vertices=set()
for (a,b,c),(d,e,f) in combinations(lines,2):
    det=a*e-b*d
    if not det:continue
    x=F(c*e-b*f,det);y=F(a*f-c*d,det)
    if inside(x,y):vertices.add((x,y))


def order(a,b):
    def half(d):return d[1]<0 or d[1]==0 and d[0]<0
    if half(a)!=half(b):return 1 if half(a) else -1
    z=a[0]*b[1]-a[1]*b[0]
    return (z<0)-(z>0)


cells={}
incid=0
for x,y in vertices:
    hits=[L for L in lines if not diff(L,x,y)]
    rays={(b,-a) for a,b,c in hits}|{(-b,a) for a,b,c in hits}
    rays=sorted(rays,key=cmp_to_key(order))
    for u,v in zip(rays,rays[1:]+rays[:1]):
        if u[0]*v[1]==u[1]*v[0]:continue
        dx=u[0]+v[0];dy=u[1]+v[1]
        def side(L):
            q=diff(L,x,y)
            return q if q else L[0]*dx+L[1]*dy
        if any(side(L)>=0 for L in domain):continue
        sig=tuple((a,b) for a,b,c in counts if side((a,b,c))<0)
        assert all(side(L)!=0 for L in counts)
        z=4*x*y
        cells[sig]=min(cells.get(sig,z),z)
        incid+=1
worst=None
for sig,z in cells.items():
    n=max(a*b for a,b in sig);m=max((a-1)*(b-1) for a,b in sig)
    val=z*n*(7-3*z*m)
    assert val>=4
    worst=val if worst is None else min(worst,val)
assert len(cells)==65
print(len(vertices),"exact arrangement vertices,",incid,"incident cell cones,",
      len(cells),"distinct interiors, min directed polynomial",worst)
