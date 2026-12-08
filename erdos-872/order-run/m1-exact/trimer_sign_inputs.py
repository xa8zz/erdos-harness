from fractions import Fraction as F
from pathlib import Path
from sys import argv

from dimer_sign_inputs import MS, PS, Q, ceil, floor
from multi_sign_inputs import inputs, powerer


def add_trimers(policy, path, c, tg, ag, bg):
    _, _, cp, cd, ca, _, ct, cs, cb = map(int, Path(policy).read_text().splitlines()[0].split())
    assert tg%ct == tg%3 == ag%cs == bg%cb == 0
    e = 1 - F(c)
    pw = powerer(e)
    rows = [r.split() for r in Path(path).read_text().splitlines()[1:]]
    rows = [r[:-1]+["0","0",r[-1]] for r in rows]
    offset = cp+cd*ca
    for i in range(tg):
        u,v = F(i,4*tg),F(i+1,4*tg)
        wu = F(v*pw(v)-u*(pw(u)+1),PS)/(1+e)
        def aw(t):
            lo=(1-t)/3
            return lo,min(F(1,2),1-3*t)-lo
        wamin = min(aw(u)[1],aw(v)[1])
        for j in range(ag):
            vv = [(t,aw(t)[0]+aw(t)[1]*s) for t in (u,v) for s in (F(j,ag),F(j+1,ag))]
            al,ah = min(a for _,a in vv),max(a for _,a in vv)
            wbu = min([F(1,2)]+[(3*a-1+t)/(2*t) for t,a in vv if t]
                      +[(1-3*t-a)/(2*t) for t,a in vv if t])
            assert wbu>=0
            # l=(1-u-a)/2 and h=min(a,(1-a)/2,1-2u-a).
            ll,lh=(1-v-ah)/2,(1-u-al)/2
            hl,hh=min(al,(1-ah)/2,1-2*v-ah),min(ah,(1-al)/2,1-2*u-al)
            for k in range(bg):
                r,s=F(k,bg),F(k+1,bg)
                bl,bh=ll*(1-r)+hl*r,lh*(1-s)+hh*s
                zl,zh=1-v-ah-bh,1-u-al-bl
                assert min(al,bl,zl)>0
                cat=offset+((i*ct//tg)*cs+j*cs//ag)*cb+k*cb//bg
                mi=floor(MS*wu*wamin*wbu/(ag*bg*ah*bh*zh))
                if mi:
                    rows.append([cat,floor(Q*u),ceil(Q*v),floor(Q*al),ceil(Q*ah),
                                 floor(Q*bl),ceil(Q*bh),floor(Q*zl),ceil(Q*zh),mi])
    with open(path,"w") as out:
        print(len(rows),file=out)
        for row in rows:print(*row,file=out)


if __name__=="__main__":
    policy,c,path=argv[1:4]
    pg,dg,sa,tg,ta,tb=map(int,argv[4:10])
    inputs(policy,pg,dg,sa,path,c)
    add_trimers(policy,path,c,tg,ta,tb)
