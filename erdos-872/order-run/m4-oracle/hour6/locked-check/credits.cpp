#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=int64_t;
using U=__int128_t;
constexpr I Q=1000000000000LL;
I ceilq(U x,U y){assert(x>=0 && y>0);return (x+y-1)/y;}
I mult(I a,I b){return ceilq(U(a)*b,Q);}
I pw(I x,I e){I r=Q;while(e){if(e&1)r=mult(r,x);x=mult(x,x);e/=2;}return r;}
I choose(I a,int b){I r=1;for(int j=1;j<=b;++j)r=r*(a-j+1)/j;return r;}
I coupon(std::array<I,3> xs,int n,I d,bool known){
    if(known){
        I slack=d;for(int i=0;i<n;++i)slack-=xs[i];
        I R=d;std::array<I,3> a;int count=0;
        for(int i=0;i<n;++i)if(xs[i]>slack)R-=xs[i];else a[count++]=xs[i];
        if(!count)return Q/2;
        if(count==1){I k=R/a[0];return ceilq(U(Q)*k,k+1);}
        for(int i=1;i<count;++i)for(int j=i;j>0&&a[j]>a[j-1];--j)std::swap(a[j],a[j-1]);
        int act=0;while(count-act>1&&a[act]*(count-act)>R)R-=a[act++];
        U den=1,nom=1;for(int j=act;j<count;++j){den*=R;nom*=(count-act)*a[j];}
        return ceilq(U(Q)*den,den+nom);
    }
    U den=1,nom=1;for(int j=0;j<n;++j){den*=d;nom*=n*xs[j];}
    return ceilq(U(Q)*den,den+nom);
}
I envelope(std::array<I,3> heads,int n,I d,I mass,I top){
    I full=mass/top,part=mass%top,r=Q;
    for(unsigned mask=0;mask<(1u<<n);++mask){
        int h=__builtin_popcount(mask);
        for(int last=0;last<=bool(part);++last)for(int t=0;t<=std::min<I>(full,3-last-h);++t){
            int rank=h+last+t;if(!rank)continue;
            std::array<I,3> es;int a=0;
            for(int j=0;j<n;++j)if(mask>>j&1)es[a++]=heads[j];
            if(last)es[a++]=part;for(int j=0;j<t;++j)es[a++]=top;
            I cp=coupon(es,rank,d,!last&&!t);
            r=mult(r,pw(cp,choose(full,t)));
        }
    }
    return r;
}
int main(){
    I m,b,c,n,h4,mem,g,db,fg;
    std::cin>>m>>b>>c>>n>>h4>>mem>>g>>db>>fg;
    I unused;
    for(I j=0;j<c+m;++j)std::cin>>unused;
    std::vector<I>cdf(n+1),tilt(m+1),base(g*g,h4),s2(c),s3(c);
    for(auto& z:cdf)std::cin>>z;for(auto& z:tilt)std::cin>>z;
    for(int a=1;a<m/2;++a)for(int i=1;i<a;++i){
        if(a+1+2*(i+1)>m)continue;
        I rh=m-a-i,rl=rh-2,lo=cdf[std::min(n/2,n*i/rh)];
        if(!lo)continue;
        I bound=std::min(h4,envelope({2*a,2*i,0},2,2*m,2*rl,std::min<I>(2*(i+1),rh)));
        auto& bb=base[(a*g/m)*g+i*g/m];bb=std::min(bb,bound);
        I save=std::max<I>(0,h4-bound-1);
        s2[a*2*c/m]+=U(save)*lo*tilt[rh]/(U(Q)*Q*(a+1)*(i+1));
    }
    for(int a=1;a<g/2;++a)for(int b=1;b<a;++b){
        if(a+1+2*(b+1)>g)continue;
        const I old=base[a*g+b];
        for(int j=1;j<b;++j){
            if(a+1+b+1+2*(j+1)>g)continue;
            I rh=g-a-b-j,rl=rh-3;
            auto pr=[&](I cap){return envelope({2*a,2*b,2*j},3,2*g,2*rl,cap);};
            I x=std::min(old,pr(2*(j+1))),y=std::min(x,pr(std::min<I>(2*(j+1),rh)));
            I cap1=cdf[std::min(n,n*j/rh)],cap2=cdf[std::min(n/2,n*j/rh)];
            U saving=U(std::max<I>(0,old-x-1))*cap1+U(std::max<I>(0,x-y-1))*cap2;
            s3[a*2*c/g]+=saving*tilt[rh*(m/g)]/(U(Q)*Q*(a+1)*(b+1)*(j+1));
        }
    }
    for(int j=0;j<c;++j)std::cout<<j<<" "<<s2[j]<<" "<<s3[j]<<"\n";
}
