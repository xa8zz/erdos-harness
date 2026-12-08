#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>

using I=std::int64_t;using W=__int128_t;
constexpr I q=1000000,M=q*q;
constexpr std::array<I,9> phi{1082590,1090225,1098230,1105513,1097120,1076688,1051494,1025370,1000000};
I floorq(W a,W b){assert(a>=0&&b>0);return I(a/b);}
I qceil(W a,W b){return floorq(a+b-1,b);}
struct Seg{I lo,hi;};
Seg times(Seg x,Seg y){return {floorq(W(x.lo)*y.lo,q),qceil(W(x.hi)*y.hi,q)};}
Seg cubed(Seg z){return {floorq(W(z.lo)*z.lo*z.lo,M),qceil(W(z.hi)*z.hi*z.hi,M)};}
I interp(I u,bool ceil){
    u=std::clamp<I>(u,0,q/2);if(u==q/2)return phi.back();
    I j=16*u/q,w=16*u%q;
    W a=W(phi[j])*(q-w)+W(phi[j+1])*w;
    return ceil?qceil(a,q):floorq(a,q);
}
I upper(Seg z){
    I a=std::max(interp(z.lo,true),interp(z.hi,true));
    for(int j=0;j<=8;++j)if(16*z.lo<=j*q && 16*z.hi>=j*q)a=std::max(a,phi[j]);
    return a;
}
I minor_phi(Seg v,Seg mass,Seg d){
    I l=floorq(W(v.lo)*mass.lo,d.hi),h=qceil(W(v.hi)*mass.hi,d.lo);
    return std::min(interp(l,false),interp(h,false));
}
I cube_root(I a,I d){
    I x=I(std::cbrt((long double)a/d)*q);
    W tgt=W(a)*q*q*q;
    auto belongs=[&](I z){return W(z)*z*z*d<=tgt;};
    while(!belongs(x))--x;
    while(belongs(x+1))++x;
    assert(belongs(x)&&!belongs(x+1));return x;
}
int main(){
    std::array<I,100> ord{},mac{};
    for(I z=500;z+2000<=1140000;z+=2000){
        Seg t=cubed({z,z+2000});
        auto ordinary_v=[&](I u,I tt,bool lower){
            I ut=lower?floorq(W(u)*tt,q):qceil(W(u)*tt,q);
            I cut=lower?qceil(W(2010000)*tt,4*(q+ut)):floorq(W(2010000)*tt,4*(q+ut));
            return std::pair<I,I>{q/2-cut,q+ut};
        };
        for(I i=0;i<100;++i){
            Seg u{i*5000,(i+1)*5000};
            if(W(u.hi)*t.hi>W(199000)*q)continue;
            Seg ut=times(u,t);
            if(z+2000<=1060000){
                auto [v0,y0]=ordinary_v(u.lo,t.hi,true);
                auto [v1,y1]=ordinary_v(u.hi,t.lo,false);
                if(v0>0){
                    Seg dest{floorq(W(v0)*y0,q+t.hi),qceil(W(v1)*y1,q+t.lo)};
                    I f=std::min(interp(dest.lo,false),interp(dest.hi,false));
                    ord[i]+=floorq(W(6000)*v0*cube_root(v0,q+t.hi)*f,M);
                }
            }
            for(I j=0;j<400;++j){
                Seg r{q+j*10000,q+(j+1)*10000};
                if(W(r.lo)*q<W(1005000)*(q+2*ut.hi) || r.hi+ut.hi>4995000)continue;
                Seg n{(990000+r.lo+ut.lo)/q,(990000+r.hi+ut.hi)/q};
                if(n.lo<2)continue;
                I c=qceil(W(2010000)*q,q+r.lo+ut.lo),cr=qceil(W(1350000)*q,q+ut.lo);
                I xl=floorq(W(q)*n.lo,4*(n.lo+1)),xh=qceil(W(q)*n.hi,4*(n.hi+1));
                I cap=qceil(W(q)*n.hi,n.hi+1);
                I v0=xl-qceil(W(t.hi)*(c+qceil(W(cap)*(c+cr),q)),8*q);
                if(v0<=0)continue;
                Seg d{q+t.lo+r.lo/2,q+t.hi+qceil(r.hi,2)},mass{q+r.lo+ut.lo,q+r.hi+ut.hi};
                I f=minor_phi({v0,xh},mass,d);
                mac[i]+=floorq(W(60000000)*v0*cube_root(v0,d.hi)*f,W(M)*r.hi);
            }
        }
    }
    std::cout<<"row,ordinary,macro,phi_upper,ratio_floor_1e12\n";
    I worst=2*M;
    for(int i=0;i<100;++i){
        I ph=upper({i*5000,(i+1)*5000}),v=floorq(W(ord[i]+mac[i])*q,ph);
        worst=std::min(worst,v);std::cout<<i<<','<<ord[i]<<','<<mac[i]<<','<<ph<<','<<v<<'\n';
    }
    std::cerr<<"archived-resolution minimum "<<worst<<'/'<<M<<'\n';
    return worst==1007679383749LL?0:3;
}
