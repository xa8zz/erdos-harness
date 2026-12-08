#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>

using I=std::int64_t;using W=__int128_t;
constexpr I Q=100000000,P=1000000000000000LL;
constexpr I K=201*Q/100,J=135*Q/100,TH=199*Q/1000;
constexpr std::array<I,9> F={108259000,109022500,109823000,110551300,109712000,
                             107668800,105149400,102537000,100000000};
I up(W a,W b){assert(a>=0&&b>0);return I((a+b-1)/b);}
I down(W a,W b){assert(a>=0&&b>0);return I(a/b);}
I ml(I x,I y){return down(W(x)*y,Q);}
I mh(I x,I y){return up(W(x)*y,Q);}
I phi(I u,bool upper){
    u=std::clamp<I>(u,0,Q/2);
    if(u==Q/2)return F[8];
    constexpr I step=Q/16;
    I j=u/step,x=u%step;
    W mix=W(F[j])*(step-x)+W(F[j+1])*x;
    return upper?up(mix,step):down(mix,step);
}
I cube(I v,I d){
    W target=W(v)*Q*Q*Q;
    I x=I(std::cbrt((long double)v/(long double)d)*Q);
    auto eval=[d](I a){return W(a)*a*a*d;};
    while(eval(x)>target)--x;
    while(eval(x+1)<=target)++x;
    assert(eval(x)<=target && eval(x+1)>target);return x;
}
I value(I v,I dh,I ol,I oh){
    I f=std::min(phi(ol,false),phi(oh,false));
    return ml(ml(v,cube(v,dh)),f);
}
int main(int argc,char**argv){
    I dz=Q/(argc>1?std::atoi(argv[1]):1000),dr=Q/(argc>2?std::atoi(argv[2]):200);
    std::cout<<"row,ordinary,macro,norm,ratio_floor_1e15\n";
    I worst=P*2;
    for(I row=0;row<100;++row){
        I a=row*(Q/200),b=a+Q/200,normal=std::max(phi(a,true),phi(b,true));
        for(I h=0;h<=8;++h)if(a<=h*(Q/16)&&h*(Q/16)<=b)normal=std::max(normal,F[h]);
        I ordinary=0,macro=0;
        for(I z=Q/2000;z<114*Q/100;z+=dz){
            I zh=std::min(z+dz,114*Q/100),tl=down(W(z)*z*z,W(Q)*Q),th=up(W(zh)*zh*zh,W(Q)*Q);
            I kl=ml(a,tl),kh=mh(b,th);
            if(kh>TH)continue;
            if(zh<=106*Q/100){
                I vl=Q/2-up(W(K)*th,4*(Q+kl)),vh=Q/2-down(W(K)*tl,4*(Q+kh));
                if(vl>0){
                    I ol=down(W(vl)*(Q+kl),Q+th),oh=up(W(vh)*(Q+kh),Q+tl);
                    ordinary+=down(W(P)*3*value(vl,Q+th,ol,oh)*(zh-z),W(Q)*Q);
                }
            }
            I rhs=up(W(1005)*(Q+2*kh),1000);
            for(I r=Q;r<5*Q;r+=dr){
                I rh=r+dr;
                if(r<rhs || rh+kh>4995*Q/1000)continue;
                I kmin=(Q+r+kl-Q/100)/Q,kmax=(Q+rh+kh-Q/100)/Q;
                if(kmin<2)continue;
                I xl=down(W(Q)*kmin,kmin+1),xh=up(W(Q)*kmax,kmax+1);
                I ell0=down(W(K)*Q,Q+rh+kh),hi0=up(W(K)*Q,Q+r+kl);
                I ellr=down(W(J)*Q,Q+kh),hir=up(W(J)*Q,Q+kl);
                I vl=down(xl,4)-up(W(th)*(hi0+mh(xh,hi0+hir)),8*Q);
                if(vl<=0)continue;
                I vh=up(xh,4)-down(W(tl)*(ell0+ml(xl,ell0+ellr)),8*Q);
                I dl=Q+tl+r/2,dh=Q+th+up(rh,2);
                I ol=down(W(vl)*(Q+r+kl),dh),oh=up(W(vh)*(Q+rh+kh),dl);
                assert(vl<=vh && ol<=oh);
                macro+=down(W(P)*3*value(vl,dh,ol,oh)*(zh-z)*dr,W(Q)*Q*rh);
            }
        }
        I ratio=down(W(ordinary+macro)*Q,normal);worst=std::min(worst,ratio);
        std::cout<<row<<','<<ordinary<<','<<macro<<','<<normal<<','<<ratio<<'\n';
    }
    std::cerr<<"minimum ratio floor "<<worst<<'/'<<P<<'\n';
    return worst<=P?3:0;
}
