#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using U=__uint128_t;using I=uint64_t;
constexpr int B=8,A=5,H=2,C=256,N=B*A*H,R=A*H;
constexpr I Q=1000000000;
I up(U n,I d){assert(d);return (n+d-1)/d;}
struct Cell{int c;I l,h,al,ah,bl,bh,m;};
int main(int narg,char**args){
    assert(narg==5);std::ifstream p(args[1]),v(args[2]),logs(args[3]);
    int G=std::atoi(args[4]);I gg=I(G)*G;
    std::array<I,6> head;for(auto &z:head)p>>z;
    assert((head==std::array<I,6>{8,4,128,32,4,2}));
    std::array<std::array<I,C>,N>K;std::array<I,N>total{},grp{};
    std::array<std::array<int,C>,R> nxt{};
    for(int s=0;s<N;++s){
        int flag=s%H,last=s/H%B,age=s/(B*H);
        grp[s]=age*H+(last*H/B);
        for(int c=0;c<C;++c){I a;p>>a;K[s][c]=a;assert(c<128||age==4||!a);
            total[s]+=a;int after=c<128?std::min(A-1,age+1):0;
            int bin=c<128?c*B/128:((c-128)/4)*B/32;
            nxt[grp[s]][c]=(after*B+bin)*H+last*H/B;
        }
        assert(flag<2&&total[s]);
    }
    int nc;v>>nc;std::vector<Cell> cells(nc);std::array<I,C>m{};
    for(auto &a:cells){v>>a.c>>a.l>>a.h>>a.al>>a.ah>>a.bl>>a.bh>>a.m;m[a.c]+=a.m;}
    std::vector<I> ell(30001);for(int i=1;i<30001;++i)logs>>ell[i];
    auto cost=[&](I k){assert(k);return k<ell.size()?ell[k]:up(Q,k);};
    std::vector<uint16_t> rt(gg+1);
    for(I i=1,k=1;i<=gg;++i){while(k*k<i)++k;rt[i]=k;}
    std::array<I,N>D;D.fill(4*Q);std::vector<std::array<I,N>> f(G+1);
    using Sums=std::array<std::array<U,C>,R>;
    auto row=[&](const Sums&acc,int s){
        U z=0;for(int c=0;c<C;++c)if(K[s][c])z+=U(K[s][c])*up(acc[grp[s]][c],m[c]);
        return up(z,total[s]);
    };
    for(int it=0;it<50;++it){
        Sums sums{};
        for(const auto& a:cells){
            I am=a.ah+2*a.bh;int r=a.bh?4:2;
            for(int g=0;g<R;++g)sums[g][a.c]+=U(a.m)*(am+up(U(r)*a.h*D[nxt[g][a.c]],Q));
        }
        std::array<I,N>nd;for(int s=0;s<N;++s){nd[s]=row(sums,s);assert(nd[s]<=D[s]);}D=nd;
    }
    for(int i=0;i<=G;++i){
        I z=I(i)*i;
        for(int s=0;s<N;++s)f[i][s]=up(U(D[s])*z,gg);
        if(i<8)continue;
        Sums sums{};
        for(const auto&a:cells){
            auto k=[&](I fixed,I least){return I((U(gg)*Q+U(z)*(Q-fixed))/(U(z)*least));};
            I stop=cost(k(0,a.ah));
            if(a.bh)stop+=cost(k(0,a.bh))+cost(k(a.ah,a.bh));
            int n=a.bh?4:2;
            std::array<I,4>miss={0,Q-a.h,a.al,a.bl};std::array<int,4> j;
            for(int k=0;k<n;++k){
                I rhs=up(U(gg)*z*a.h,Q*gg+z*miss[k]);
                j[k]=rt[rhs];assert(j[k]<i);
            }
            for(int g=0;g<R;++g){
                int s=nxt[g][a.c];I x=stop;
                for(int h=0;h<n;++h)x+=f[j[h]][s];
                sums[g][a.c]+=U(x)*a.m;
            }
        }
        for(int s=0;s<N;++s)f[i][s]=std::min(f[i][s],row(sums,s));
    }
    Sums sums{};
    auto locate=[&](I u,I miss){return rt[std::min(gg,up(U(u)*gg,miss))];};
    for(auto&a:cells){
        I st=a.bh?cost(Q/a.ah)+cost(Q/a.bh):0;
        std::array<int,3>j={locate(a.h,Q-a.h),0,0};
        if(a.bh){j[1]=locate(a.h,a.al);j[2]=locate(a.h,a.bl);}
        for(int g=0;g<R;++g){int s=nxt[g][a.c];I l=st+f[j[0]][s];
            if(a.bh)l+=f[j[1]][s]+f[j[2]][s];sums[g][a.c]+=U(l)*a.m;}
    }
    for(auto z:m)std::cout<<z<<" ";std::cout<<"\n";
    for(auto &r:sums){for(int c=0;c<C;++c)std::cout<<up(r[c],m[c])<<" ";std::cout<<"\n";}
}
