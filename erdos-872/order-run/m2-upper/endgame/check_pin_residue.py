from fractions import Fraction as F
from functools import total_ordering
from check_ternary_energy import Q, root, check


@total_ordering
class Alg:
    # a * z**j, z**37=2; exact ordering by positive 37th powers.
    def __init__(self, a=1, j=0):
        j = int(j)
        a = F(a)
        q, self.j = divmod(j, 37)
        self.a = a * F(2)**q
        self.key = self.a**37 * 2**self.j

    def __mul__(self, other):
        return Alg(self.a * other.a, self.j + other.j)

    def __eq__(self, other):
        return self.key == other.key

    def __lt__(self, other):
        return self.key < other.key

    def bounds(self, lo, hi):
        return self.a * lo**self.j, self.a * hi**self.j


ONE = Alg()
CAP = Alg(F(51,50))


def deviations(cost, base):
    def ratio(k):
        return Alg(F(base,k),cost*(k-base))
    candidates = [(k,ratio(k)) for k in range(1,base+1) if ratio(k)<=CAP]
    k=base+1
    while ratio(k)<=CAP:
        candidates.append((k,ratio(k)))
        k+=1
    return candidates


def residue_optima(with_pin):
    light=deviations(4,13)
    middle=deviations(15,4)
    pin=deviations(1,53)
    assert deviations(37,1)==[(1,ONE),(2,ONE)]
    edges=[(cost*(k-base)%37,factor)
           for cost,base,opts in [(4,13,light),(15,4,middle)]
           for k,factor in opts if k!=base]
    assert all(factor>ONE for _,factor in edges)
    best=[None]*37
    best[0]=ONE
    for _ in range(36):
        nextbest=best.copy()
        for a,c in enumerate(best):
            if c is None:continue
            for d,factor in edges:
                value=c*factor
                if value>CAP:continue
                b=(a+d)%37
                if nextbest[b] is None or value<nextbest[b]:
                    nextbest[b]=value
        best=nextbest
    assert all(v is not None for v in best)
    opts=[(0,ONE)] if not with_pin else [(k-53,c) for k,c in pin]
    slack=[(0,ONE),(1,Alg(1,1))]
    assert Alg(1,2)>CAP
    result=[]
    for j in range(37):
        result.append(min(best[(j-d-l)%37]*c*s for d,c in opts for l,s in slack))
    assert all(ONE<=v<=CAP for v in result)
    return result


def exact_margin_bounds():
    lo,hi=root(37,2,1)
    z0,z1=F(lo,Q),F(hi,Q)
    assert F(54,53)**37<2<F(53,52)**37
    assert Alg(F(13,14),4)>ONE
    assert Alg(F(4,3),-15)>ONE
    # .0187 < λ0 < .0188 and 2.718 < e < 2.719, by short
    # alternating log / exp series or the exact rational checks below.
    # log z = 2 sum_{j>=0} [((z−1)/(z+1))^(2j+1)/(2j+1)].
    def log_bounds(z):
        s=(z-1)/(z+1)
        l=2*sum(s**k/k for k in range(1,12,2))
        return l,l+2*s**13/(13*(1-s*s))
    la,lb=log_bounds(z0)[0],log_bounds(z1)[1]
    assert F(187,10000)<la<lb<F(188,10000)
    # rational e interval via Taylor plus geometric remainder.
    term=F(1); elo=term
    for k in range(1,12):
        term/=k
        elo+=term
    ehi=elo+term/F(12)/(1-F(1,13))
    assert F(2718,1000)<elo<ehi<F(2719,1000)
    # Uniform G for optional mass >=2:
    # g(x) >= ((e−1)λ−(eλ)^2) x for x<=2.
    assert (elo-1)*la-(ehi*lb)**2>F(29,1000)
    # g on [2,37] is bounded by h(x)=log(1+eλx)−λx,
    # concave; h(37)>1−log2>.3.
    assert 1+elo*37*la>ehi
    assert 37*lb<F(7,10)
    # For x>=37 to110, g >= log(1+exp(-110λ)) > .1;
    # need exp(110λ)<9. Bound exp(110λ)<e^2 exp(.1).
    assert 110*lb<F(21,10)
    assert ehi**2/(1-F(1,10))<9
    assert F(5,100)-lb>F(3,100)
    # Small optional repair, including perturbation reserve:
    # e/2 exp(−3.1 λ) × (1−.05) > 1.02, by exp(-x)>=1-x.
    assert elo/2*(1-F(31,10)*lb)*F(95,100)>F(102,100)
    # Nominal margin for all k=1,2:
    assert elo/2*(1-3*lb)>F(127,100)
    values=[residue_optima(flag) for flag in (False,True)]
    means=[]
    for flag,opts in zip((False,True),values):
        boxes=[v.bounds(z0,z1) for v in opts]
        means.append(tuple(sum(b[i] for b in boxes)/37 for i in range(2)))
        print("pin",int(flag),"deviations",
              [k for k,_ in deviations(1 if flag else 4,53 if flag else 13)],
              "mean residue defect enclosure scaled 10^12:",
              means[-1][0]*10**12//1, -((-means[-1][1]*10**12)//1))
    mlo,mhi=z0**53/53,z1**53/53
    plo,phi=mlo/(1+mlo),mhi/(1+mhi)
    # interval mix with pin inclusion probability
    low=min((1-p)*means[0][0]+p*means[1][0] for p in (plo,phi))
    high=max((1-p)*means[0][1]+p*means[1][1] for p in (plo,phi))
    assert 1<=low<=high<F(102,100)
    print("common mean defect enclosure scaled 10^12:",
          low*10**12//1,-((-high*10**12)//1))
    print("all 74 exact residue optima and rational optional margins passed")


if __name__=="__main__":
    check()
    exact_margin_bounds()
