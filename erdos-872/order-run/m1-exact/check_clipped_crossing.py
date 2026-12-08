from fractions import Fraction as F
from pathlib import Path
from sys import argv


cs=list(map(F,".60122 .60118 .60114 .60110 .60107 .60104 .60102".split()))
ns=[2000807132,2000563880,2000319185,2000074367,1999890681,1999707111,1999584805]
if len(argv)>1:
    vals=[line.split()[-1] for line in Path(argv[1]).read_text().splitlines() if "directed upper pressure" in line]
    assert list(map(F,vals))==[F(n,10**9) for n in ns]
lo,hi=cs[-1],cs[0];A,B=F(ns[-1],10**9),F(ns[0],10**9);s=(2-A)/(B-A)
assert F(ns[4],10**9)<2 and (1-s)*A+s*B==2 and 0<s<1 and A!=B
r=lo+s*(hi-lo);assert r==F(36736300627,61116350000)
assert all(a+F(2*10**9-x,y-x)*(b-a)<=r for a,x in zip(cs,ns) for b,y in zip(cs,ns) if x<2*10**9<y)
clean=F(".60108794");t=(clean-lo)/(hi-lo);k,d=t.numerator,t.denominator
assert t==F(3397,10000) and ns[-1]**(d-k)*ns[0]**k<(2*10**9)**d
print("strict direct sign",cs[4],F(ns[4],10**9),"AM-GM floor",r,"strict Holder floor",clean)
