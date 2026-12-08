"""Directed all-rank sign after dyadic remote holes and capped near cloning."""

from fractions import Fraction as F

from single_pivot_pressure import S, floor, sign


def main():
    u,d,D = F(99,200),F(3,8),2000
    cap=1<<(D+30)
    base=F(sign(d,u,256),S)
    tail=(2*u)**(D+1)/((1-u)*(1-2*u))
    by_distance=(1-tail)*(1-F((1<<D)-1,cap+1))
    by_scale=1-tail-2*((1<<D)-1)/((1-u)*cap)
    m=d*u/(d+1)
    moment=lambda j: d*u**j/(d+j)
    q=sum(moment(j) for j in range(1,33))+moment(33)/(1-u)
    loss=1-min(by_distance,by_scale)
    expected_log_cost=q*(1-m)/(1-2*m)+loss/(1-loss)
    assert expected_log_cost<F(2,3)
    print("cap = 2^2030; max expected negative log pivot factor <",
          f"{-floor(-expected_log_cost*S)}/{S}")
    for name,r in [("distance cutoff 2000",by_distance),("physical scale cutoff 2^2030",by_scale)]:
        mass=floor(S*r*base)
        assert mass>2*S
        print(name,"certified c=5/8 pressure >=",f"{mass}/{S}")


if __name__=="__main__":
    main()
