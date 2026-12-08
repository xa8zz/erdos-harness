#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

using I = std::int64_t;
using U = __int128_t;

constexpr I S = 1000000, Scale = S * S;
constexpr I Theta = 199000, K = 2010000, Kr = 1350000;
constexpr I Eps = 5000, CapacitySlack = 10000;
constexpr I DU = 5000, DW = 2000, DR = 10000, Knot = 62500;
constexpr std::array<I,9> F = {
    1082590,1090225,1098230,1105513,1097120,1076688,1051494,1025370,1000000
};

I up(U a, U b) { return (a + b - 1) / b; }
I down(U a, U b) { return a / b; }
I ml(I a,I b) { return down(U(a)*b,S); }
I mh(I a,I b) { return up(U(a)*b,S); }
I dh(I a,I b) { return up(U(a)*S,b); }
I cube_low(I w) { return down(U(w)*w*w,U(S)*S); }
I cube_high(I w) { return up(U(w)*w*w,U(S)*S); }
I cbrt_low(I v,I d) {
    I lo=0,hi=S;
    while(lo<hi){
        I x=(lo+hi+1)/2;
        if(U(x)*x*x*d<=U(v)*S*S*S) lo=x;
        else hi=x-1;
    }
    return lo;
}
I f_at(I u,bool upper) {
    u=std::clamp<I>(u,0,S/2);
    if(u==S/2) return F.back();
    I j=u/Knot,x=u%Knot;
    U p=U(F[j])*(Knot-x)+U(F[j+1])*x;
    return upper?up(p,Knot):down(p,Knot);
}
I fmin(I l,I h) {
    assert(l<=h);
    return std::min(f_at(l,false),f_at(h,false));
}
I fmax(I l,I h) {
    I a=std::max(f_at(l,true),f_at(h,true));
    for(I j=0;j<=8;++j) if(l<=j*Knot&&j*Knot<=h) a=std::max(a,F[j]);
    return a;
}
I ordinary(I l,I h) {
    I ans=0;
    for(I w=500;w+DW<=1060000;w+=DW){
        I t=cube_low(w),T=cube_high(w+DW);
        if(U(h)*T>U(Theta)*S) continue;
        I v=S/2-up(U(K)*T,4*(S+ml(l,T)));
        if(v<=0) continue;
        I V=S/2-down(U(K)*t,4*(S+mh(h,t)));
        I y=down(U(v)*(S+ml(l,T)),S+T);
        I Y=up(U(V)*(S+mh(h,t)),S+t);
        I rho=cbrt_low(v,S+T);
        ans+=down(U(3)*DW*v*rho*fmin(y,Y),Scale);
    }
    return ans;
}
I macro(I l,I h) {
    I ans=0;
    for(I w=500;w+DW<=1140000;w+=DW){
        I t=cube_low(w),T=cube_high(w+DW);
        if(U(h)*T>U(Theta)*S) continue;
        I ut=ml(l,t),UT=mh(h,T);
        for(I r=S;r+DR<=5*S;r+=DR){
            I R=r+DR;
            if(U(r)*S<U(S+Eps)*(S+2*UT) || R+UT>5*S-Eps) continue;
            I k=(S+r+ut-CapacitySlack)/S,m=(S+R+UT-CapacitySlack)/S;
            if(k<2) continue;
            I beta=down(U(S)*k,4*(k+1)),Beta=up(U(S)*m,4*(m+1));
            I Alpha=up(U(S)*m,m+1);
            I c=dh(K,S+r+ut),cr=dh(Kr,S+ut);
            I v=beta-up(U(T)*(c+mh(Alpha,c+cr)),8*S);
            if(v<=0) continue;
            I d=t+S+r/2,D=T+S+(R+1)/2;
            I y=down(U(v)*(S+r+ut),D);
            I Y=up(U(Beta)*(S+R+UT),d);
            I rho=cbrt_low(v,D);
            ans+=down(U(3)*DW*DR*v*rho*fmin(y,Y),U(Scale)*R);
        }
    }
    return ans;
}
int main(){
    I minratio=2*Scale,where=0,ar=0,mr=0;
    for(I l=0;l<S/2;l+=DU) {
        I h=l+DU,a=ordinary(l,h),m=macro(l,h);
        I ratio=down(U(a+m)*S,fmax(l,h));
        if(ratio<minratio) minratio=ratio,where=l,ar=a,mr=m;
    }
    std::cout<<"minimum row ratio "<<minratio<<"/"<<Scale
             <<" on state interval starting "<<where<<"/"<<S
             <<", ordinary mass "<<ar<<"/"<<Scale
             <<", macro mass "<<mr<<"/"<<Scale<<"\n";
    assert(minratio>Scale);
}
