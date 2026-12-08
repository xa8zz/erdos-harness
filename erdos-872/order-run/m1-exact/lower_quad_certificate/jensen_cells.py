from fractions import Fraction as F
from pathlib import Path
from sys import argv

from dimer_sign_inputs import MS, PS, Q, ceil, floor
from multi_sign_inputs import powerer


def jensen(policy,path,c,pg,dg,da,tg,ta,tb,upper=False,ranks=(1,2,3),indexed=False):
    h=list(map(int,Path(policy).read_text().splitlines()[0].split()))
    _,_,cp,cd,ca,_,ct,cs,cb=h[:9]
    assert pg%cp==dg%cd==da%ca==tg%ct==tg%3==ta%cs==tb%cb==dg%4==0
    e=1-F(c);pw=powerer(e);rows=[]
    def moments(u,v,A,B,j):
        def I(k):
            l=F(v**k*pw(v)-u**k*(pw(u)+1),PS)/(e+k)
            r=F(v**k*(pw(v)+1)-u**k*pw(u),PS)/(e+k)
            return l,r
        def T(k):
            l,r=I(k);ll,rr=I(k+1)
            return (min(A*l,A*r)+min(B*ll,B*rr),max(A*l,A*r)+max(B*ll,B*rr))
        M,H=T(j);ml,mh=T(j+1);assert M>0
        return H if upper else M,max(u,ml/H),min(v,mh/M)
    def add(j,u,v,lo,hi,m,ind=()):
        mi=ceil(MS*m) if upper else floor(MS*m)
        if mi<=0:return
        row=[j,floor(Q*u),ceil(Q*v)]
        for x,y in zip(lo,hi):row.extend((floor(Q*x),ceil(Q*y)))
        rows.append(list(ind)+row+[0]*(9-len(row))+[mi] if indexed else row+[0]*(9-len(row))+[mi])
    for i in (range(pg) if 1 in ranks else ()):
        u,v=F(i**3,2*pg**3),F((i+1)**3,2*pg**3)
        M,el,eh=moments(u,v,1,0,0)
        m=M/(1-el)
        if upper:m=M*((v-eh)/(1-u)+(eh-u)/(1-v))/(v-u)
        add(i*cp//pg,u,v,[1-v],[1-u],m)
    for i in (range(dg) if 2 in ranks else ()):
        u,v=F(i,3*dg),F(i+1,3*dg)
        A,B=(F(0),F(1,2)) if v<=F(1,4) else (F(1,2),F(-3,2))
        M,el,eh=moments(u,v,A,B,0)
        for j in range(da):
            s0,s1=F(j,da),F(j+1,da);sm=(s0+s1)/2
            def a(z,s):return (1-z)/2+(A+B*z)*s
            coords=[(a(z,s),1-z-a(z,s)) for z in (u,v) for s in (s0,s1)]
            mean=[(a(z,sm),1-z-a(z,sm)) for z in (el,eh)]
            denom=max(x for x,y in mean)*max(y for x,y in mean)
            m=M/(da*denom)
            if upper:
                gu=sum(1/(a(u,s)*(1-u-a(u,s))) for s in (s0,s1))/2
                gv=sum(1/(a(v,s)*(1-v-a(v,s))) for s in (s0,s1))/2
                m=M*max((v-z)*gu+(z-u)*gv for z in (el,eh))/((v-u)*da)
            add(cp+(i*cd//dg)*ca+j*ca//da,u,v,
                [min(x for x,y in coords),min(y for x,y in coords)],
                [max(x for x,y in coords),max(y for x,y in coords)],m)
    start=cp+cd*ca
    for i in (range(tg) if 3 in ranks else ()):
        u,v=F(i,4*tg),F(i+1,4*tg)
        A,B=(F(1,6),F(1,3)) if v<=F(1,6) else (F(2,3),F(-8,3))
        M,el,eh=moments(u,v,A,B,1)
        if upper:MU,el0,eh0=moments(u,v,A,B,0)
        def a(z,s):return (1-z)/3+(A+B*z)*s
        def width(z,s):
            x=a(z,s)
            return min(3*x-1+z,z,1-3*z-x)/2
        for j in range(ta):
            s0,s1=F(j,ta),F(j+1,ta)
            av=[a(z,s) for z in (u,v) for s in (s0,s1)]
            al,ah=min(av),max(av)
            ll,lh=(1-v-ah)/2,(1-u-al)/2
            hl,hh=min(al,(1-ah)/2,1-2*v-ah),min(ah,(1-al)/2,1-2*u-al)
            parts=[]
            for s,sm in ((s0,(2*s0+s1)/3),(s1,(s0+2*s1)/3)):
                ratios=[width(v,s)/v]
                ratios.append(width(u,s)/u if u else (F(1,2) if s else F(0)))
                rr=min(ratios);assert rr>=0
                if not rr:continue
                ea=max(a(z,sm) for z in (el,eh))
                llo=min((1-z-a(z,sm))/2 for z in (el,eh))
                lhi=max((1-z-a(z,sm))/2 for z in (el,eh))
                # Min of affine functions of (z,a) is concave.
                wu=min((3*ea-1+eh)/2,eh/2,(1-3*el-min(a(z,sm) for z in (el,eh)))/2)
                def interp(z):
                    low=width(u,s0)*(s1-sm)+width(u,s1)*(sm-s0)
                    high=width(v,s0)*(s1-sm)+width(v,s1)*(sm-s0)
                    return ((v-z)*low+(z-u)*high)/((v-u)*(s1-s0))
                wl=min(interp(el),interp(eh))
                parts.append((rr,ea,llo,lhi,wl,wu))
            for k in range(tb):
                l,h=F(k,tb),F(k+1,tb);y=(l+h)/2
                lower=ll*(1-l)+hl*l;upperb=lh*(1-h)+hh*h
                m=F(0)
                for rr,ea,llo,lhi,wl,wu in parts:
                    # E[z_last]=E[(1-u-a)/2]-E[width]*y.
                    den=ea*(lhi+wu*y)*(lhi-wl*y)
                    assert den>0
                    m+=rr/den
                m*=M/(2*ta*tb)
                if upper:
                    sm=(s0+s1)/2;ax=max(a(z,sm) for z in (el0,eh0));an=min(a(z,sm) for z in (el0,eh0))
                    wid=min(3*ax-1+eh0,eh0,1-3*el0-an)/2
                    m=MU*wid/(ta*tb*al*lower*(1-v-ah-upperb))
                add(start+((i*ct//tg)*cs+j*cs//ta)*cb+k*cb//tb,u,v,
                    [al,lower,1-v-ah-upperb],[ah,upperb,1-u-al-lower],m,(i,j,k))
    with open(path,"w") as out:
        print(len(rows),file=out)
        for row in rows:print(*row,file=out)


if __name__=="__main__":
    jensen(argv[1],argv[2],argv[3],*map(int,argv[4:10]),upper=len(argv)>10)
