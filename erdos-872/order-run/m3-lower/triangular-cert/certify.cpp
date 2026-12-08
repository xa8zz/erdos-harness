#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using I=std::uint64_t;
using U=__uint128_t;

#include "grid.h"

constexpr I J=36;
constexpr I stride=q2*q3,hist=q*stride,rows=hist*J;
constexpr I Scale=1000000000, Step=125000000, Cap=J*Step;

I ceildiv(U a,U b){return (a+b-1)/b;}
I advance(I v,I old){
    return ceildiv(U(Orbit)*v,Orbit-v)
        +ceildiv(U(Orbit)*Orbit*v,U(Orbit)*Orbit-U(Top)*v)
        +ceildiv(U(2)*v*old,Orbit);
}

int main(){
    std::vector<std::uint32_t> M(rows*q),jump(rows);
    std::vector<unsigned char> safe(rows);
    std::vector<double> f(rows,1),g(rows);
    for(I i=0;i<hist;++i){
        auto [a,b,c]=std::array<I,3>{i/stride,(i/q3)%q2,i%q3};
        auto up=std::array<I,3>{H[(a+1)*(Grid/q)],H[(b+1)*(Grid/q2)],H[(c+1)*(Grid/q3)]};
        I prefix=(a/(q/q2))*q3+b/(q2/q3);
        U prod=U(up[0])*up[1]*up[2],cube=U(Orbit)*Orbit*Orbit;
        U p=1,scale=1;
        std::array<I,8>sums={};
        for(I l=0;l<3;++l){
            p*=up[l];scale*=Orbit;
            I x=(U(Orbit-up[l])*scale)/p;
            for(I j=0;j<(I(1)<<l);++j)sums[(I(1)<<l)+j]=sums[j]+x;
        }
        std::array<I,Grid> part={};
        for(I j=0;j<Grid;++j)for(I x=1;x<8;++x){
            I k=(Orbit+sums[x]-1)/(Orbit-L[j])+1;
            I b0=I(1)<<(std::bit_width(k)-1);
            part[j]+=ceildiv(PayPrice,b0);
        }
        for(I k=0;k<J;++k){
            I S=(k+1)*Step,next=advance(up[2],S),row=i*J+k;
            if(next>Cap)continue;
            jump[row]=prefix*J+std::min(J-1,next/Step);
            I full=advance(up[0],advance(up[1],next));
            I far=ceildiv(U(8)*prod*S,cube);
            safe[row]=part[0]+ceildiv(U(far)*PayPrice,Orbit)<=7*PayPrice/8;
            for(I j=0;j<Grid;++j){
                if(advance(H[j+1],full)>Cap)continue;
                I loss=part[j]+ceildiv(U(Orbit-L[j])*far*PayPrice,U(Orbit)*Orbit);
                if(loss>=PayPrice)continue;
                I W=U(10)*(PL[j+1]-PH[j])*Orbit/(U(7)*(Orbit-L[j]));
                I w=U(W)*(PayPrice-loss)/(U(PayPrice)*PayPrice/Scale);
                assert(M[row*q+j/2]+w<=UINT32_MAX);
                M[row*q+j/2]+=w;
            }
        }
    }
    for(int n=0;n<35;++n){
        double mx=0;
        for(I i=0;i<rows;++i){
            double z=0;I to=jump[i];
            for(I j=0;j<q;++j,to+=stride*J)z+=M[i*q+j]*f[to];
            g[i]=z;mx=std::max(mx,z);
        }
        for(I i=0;i<rows;++i)f[i]=g[i]/mx;
    }
    std::vector<I> w(rows);
    for(I i=0;i<rows;++i){
        w[i]=f[i]*Scale;
        if(i%J)assert(w[i]<=w[i-1]);
    }
    assert(w[0]>0);
    I ratio=2*PayPrice,idx=0;
    for(I i=0;i<rows;++i)if(w[i]){
        I sum=0,to=jump[i];
        for(I j=0;j<q;++j,to+=stride*J)sum+=I(M[i*q+j])*w[to];
        I r=U(sum)*PayPrice/(U(w[i])*Scale);
        if(r<ratio)ratio=r,idx=i;
    }
    std::cout<<"triangular half-normalized lower ratio "<<ratio<<"/"<<PayPrice
             <<" at row "<<idx<<"; initial witness "<<w[0]<<"\n";
    assert(ratio>PayPrice);
    std::vector<int> dist(rows,-1);
    I count=0, reached=0, min_pos=Scale;
    for(I i=0;i<rows;++i)if(w[i]){
        ++count;
        min_pos=std::min(min_pos,w[i]);
        if(safe[i])dist[i]=0,++reached;
    }
    const I initially_safe=reached;
    int maximum=0;
    while(reached<count){
        I new_nodes=0;
        for(I i=0;i<rows;++i)if(w[i]&&dist[i]<0){
            I to=jump[i];
            for(I j=0;j<q;++j,to+=stride*J){
                if(M[i*q+j]&&dist[to]==maximum){
                    dist[i]=maximum+1;++new_nodes;break;
                }
            }
        }
        if(!new_nodes)break;
        ++maximum;
        reached+=new_nodes;
    }
    std::cout<<"positive states "<<count<<"; terminal-safe "<<initially_safe
             <<"; can reach terminal-safe "<<reached<<"; max length "<<maximum
             <<"; minimum positive witness "<<min_pos<<"/"<<Scale<<"\n";
    assert(reached==count);
}
