#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using I=std::int64_t;
using W=__int128_t;
constexpr I Q=I(1)<<37;
I up(W a,W b){assert(a>=0 && b>0);return I((a+b-1)/b);}
I price(const std::array<I,4>& x,int count,int heads,int exact,I d){
    I v=Q;
    for(int subset=1;subset<1<<count;++subset){
        int k=__builtin_popcount((unsigned)subset);
        if(k>3 || (subset&((1<<heads)-1))==((1<<heads)-1))continue;
        I den=1,prod=1;
        for(int i=0;i<count;++i)if(subset>>i&1){den*=d;prod*=x[i];}
        if(!prod)continue;
        if(k==1 && (subset&exact)){
            I floor=d/prod;v=up(W(v)*floor,floor+1);
        }else v=up(W(v)*den,den+(k==1?1:k==2?4:27)*prod);
    }
    return v;
}
I rank4(I a,I b,I g){
    I d=2*g,remaining=2*(g-a-b-2),cap=std::min(2*(b+1),g-a-b);
    if(!cap || remaining>cap*20)return Q;
    std::vector<I>x{2*a,2*b};
    while(remaining>0){I n=std::min(cap,remaining);x.push_back(n);remaining-=n;}
    I v=Q;
    for(int i=0;i<(int)x.size();++i){
        if(i<2){I s=d/x[i];v=up(W(v)*s,s+1);}
        else v=up(W(v)*d,d+x[i]);
        for(int j=0;j<i;++j){
            I den=d*d;v=up(W(v)*den,den+4*x[i]*x[j]);
            for(int k=0;k<j;++k){
                I dd=den*d;v=up(W(v)*dd,dd+27*x[i]*x[j]*x[k]);
            }
        }
    }
    return v;
}
int main(int argc,char** argv){
    if(argc!=3)return 2;
    I g=std::atoi(argv[1]),K=std::atoi(argv[2]),den=2*g*K;
    if(g%(2*K) || g%8 || g>2000 || K>60)return 2;
    std::vector<I> mass(g/2);
    for(I& m:mass)if(!(std::cin>>m))return 2;
    I hlow,hhigh,cu;
    if(!(std::cin>>hlow>>hhigh>>cu))return 2;
    I capgrid;
    if(!(std::cin>>capgrid))return 2;
    std::vector<I> F(capgrid+1),neg(g+1);
    if(capgrid){
        for(auto&v:F)if(!(std::cin>>v))return 2;
        for(auto&v:neg)if(!(std::cin>>v))return 2;
    }
    std::vector<std::vector<I>> M(K+1,std::vector<I>(K+1,0));
    for(I j=0;j<=K;++j)M[0][j]=up(W(cu)*hhigh,Q);
    I n2=0,n3=0;
    auto feed=[&](I u,I a,I b,int nh,I child){
        std::array<I,4>x{};int count=0;
        if(nh==1)x[count++]=(g-u-1)*2*K;
        if(nh==2){x[count++]=a*(2*K);x[count++]=b*(2*K);}
        int exact=(1<<count)-1;
        if(!child){x[count++]=u*K;x[count++]=u*K;}
        else{
            int l=child-1;
            exact|=1<<count;
            x[count++]=u*(2*K-l-1);x[count++]=u*l;
        }
        return price(x,count,nh,exact,den);
    };
    for(I u=0;u<g/2;++u){
        I row=1+u/(g/(2*K));
        for(I j=0;j<=K;++j)M[row][j]+=up(W(mass[u])*g*feed(u,0,0,1,j),W(Q)*(g-u-1));
        for(I a=0;a<g/2;++a){
            if(2*(a+1)<g-u-1 || a>g-2*u)continue;
            I bl=std::max<I>({g-u-a-2,u,g/4});
            I al=std::max<I>(a,g/4);
            for(I j=0;j<=K;++j){
                I excess=std::max<I>(0,feed(u,al,bl,2,j)-hlow);
                M[0][j]+=up(W(mass[u])*g*excess,W(Q)*al*bl);
            }
            ++n2;
        }
        for(I a=0;a<g/2;++a)for(I b=0;b<=std::min(a+1,(g-a)/2);++b){
            I tl=g-u-a-b-3,th=g-u-a-b;
            if(th<u || tl>b+1 || th<g/8)continue;
            tl=std::max<I>({tl,u,g/8});
            I al=std::max<I>(a,g/8),bl=std::max<I>(b,g/8);
            I pr=price({al*2*K,bl*2*K,tl*2*K,u*2*K},4,3,7,den);
            I excess=std::max<I>(0,pr-hlow);
            I term=up(W(mass[u])*g*excess,W(Q)*al*bl*tl);
            for(I j=0;j<=K;++j)M[0][j]+=term;
            ++n3;
        }
    }
    if(capgrid){
        I credit=0;
        for(I a=1;a<g/2;++a)for(I b=1;b<a && a+1+2*(b+1)<=g;++b){
            I rh=g-a-b,idx=std::min(capgrid/2,b*capgrid/rh);
            if(!F[idx])continue;
            I delta=std::max<I>(0,hlow-rank4(a,b,g));
            credit+=I(W(delta)*F[idx]*neg[rh]/(W(Q)*Q*(a+1)*(b+1)));
        }
        for(I j=0;j<=K;++j){assert(M[0][j]>credit);M[0][j]-=credit;}
        std::cerr<<"directed wholly-contained rank4+ credit "<<credit<<'/'<<Q<<'\n';
    }
    for(auto& r:M){for(I v:r)std::cout<<v<<' ';std::cout<<'\n';}
    std::cerr<<"rank2/rank3 possibly intersecting boxes "<<n2<<' '<<n3<<'\n';
}
