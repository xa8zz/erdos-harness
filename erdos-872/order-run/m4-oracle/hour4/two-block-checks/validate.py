from csv import DictReader
from fractions import Fraction as F
from pathlib import Path


here=Path(__file__).parent
D=10**14
ht=[1082590,1090225,1098230,1105513,1097120,1076688,1051494,1025370,1000000]
slopes=[F(16*(y-x),10**6) for x,y in zip(ht,ht[1:])]
assert all(x>0 for x in slopes[:3]) and all(x<0 for x in slopes[3:])
print("phi slopes:", *slopes)
p=F(201,200); pitch=F(251,125); th=F(199,1000); stride=F(67,50)
small0=p-(1+p)/pitch
smallslope=2*p-(1+2*p)/pitch-F(1,2)
big=1-(1+th)/stride-th/2
ordinary=1-(1+th)/pitch-th/2
assert small0>F(5,1000) and smallslope>0 and big>F(5,1000) and ordinary>F(5,1000)
assert 1+small0-(1/pitch)>F(5,1000)
print("extra-pivot small intercept, slope, big endpoint, ordinary endpoint:", small0,smallslope,big,ordinary)
assert F(1,1)/(1+F(999,200)) > F(".1667")
assert (1+th)/(1+th+p*(1+2*th))<=1/(1+p)<F(".499")
assert p/(1+p)>F(".501")
assert F(999,1199)<F(".83325") and 1/(1+th)>F(".8339")
assert th/(1+th)<F(".1661") and th/(2+th)<F(".1")
assert F(1009,1000)**4000>8*10**12
print("sharp rows on all independent grids:")
for name,expected in [('independent-100',100871669841365),('trimmed-100',100985652299895),('alternate-100',100923698862879),('strict-100',100904002805952)]:
    with (here/(name+".csv")).open() as f:
        rows=[list(map(int,r.values())) for r in DictReader(f)]
    assert len(rows)==100 and [r[0] for r in rows]==list(range(100))
    assert all(r[4]==(r[1]+r[2])*10**7//r[3] for r in rows)
    mn=min(rows,key=lambda x:x[4])
    assert mn[4]==expected and expected*10**12>1007679383749*D
    print(name, mn[:5], 'cell counts',sum(r[5] for r in rows),sum(r[6] for r in rows))
