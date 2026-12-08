#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include "triangle_grid.h"

using Z = unsigned long long;
using W = __uint128_t;
constexpr Z n0=64,n1=32,n2=16,ns=36,sstep=D/8,Smax=ns*sstep;
constexpr Z width=n0*n1*n2*ns,scale=1000000000,holes=1ULL<<50;
constexpr Z nstride=n1*n2*ns;

Z up(W a,W b){return (a+b-1)/b;}
Z push(Z v,Z tail){
    return up(W(D)*v,D-v)+up(W(D)*D*v,W(D)*D-W(Top)*v)+up(W(2)*v*tail,D);
}

int main(){
    std::vector<uint32_t> ker(width*n0),dest(width);
    std::vector<uint8_t> safe(width);
    const W D3=W(D)*D*D;
    Z most=0,events=0;
    for(Z i=0;i<n0;i++)for(Z j=0;j<n1;j++)for(Z k=0;k<n2;k++){
        const std::array<Z,3> vs={hi[(i+1)*F/n0],hi[(j+1)*F/n1],hi[(k+1)*F/n2]};
        W pp=W(vs[0])*vs[1]*vs[2];
        const std::array<W,3> num={W(D-vs[0])*vs[1]*vs[2],
                                    W(D-vs[1])*D*vs[2],W(D-vs[2])*D*D};
        std::array<Z,F> near{};
        for(Z e=0;e<F;e++){
            for(Z m=1;m<8;m++){
                W avail=pp;
                for(Z t=0;t<3;t++)if(m>>t&1)avail+=num[t];
                Z count=1+(W(D)*avail-1)/(pp*(D-lo[e]));
                Z block=std::bit_floor(count);
                assert(block<=holes);
                near[e]+=holes/block;
            }
        }
        for(Z t=0;t<ns;t++){
            Z row=(((i*n1+j)*n2+k)*ns+t);
            Z tail=(t+1)*sstep,working=push(vs[2],tail);
            if(working>Smax)continue;
            dest[row]=((i*n1/n0)*n2+j*n2/n1)*ns+up(working,sstep)-1;
            Z front=push(vs[0],push(vs[1],working));
            Z far=up(W(8)*pp*tail,D3);
            Z at_zero=near[0]+up(W(far)*holes,D);
            safe[row]=at_zero<=holes*7/8;
            Z mass=0;
            for(Z f=0;f<F;f++){
                if(push(hi[f+1],front)>Smax)continue;
                Z debit=near[f]+up(W(far)*(D-lo[f])*holes,W(D)*D);
                if(debit>=holes)continue;
                Z gain=holes-debit;
                Z tile=W(pow_lo[f+1]-pow_hi[f])*10*D/(7*(D-lo[f]));
                Z w=W(tile)*gain*scale/(W(Y)*holes);
                auto& a=ker[row*n0+f*n0/F];
                assert(w<=UINT32_MAX-a);
                a+=w;mass+=w;events+=w!=0;
            }
            most=std::max(most,mass);
        }
    }
    std::cout<<"active integrated tiles "<<events<<"; max row mass "<<most<<"/"<<scale<<std::endl;
    assert(most<3*scale);
    std::vector<Z> h(width,scale),kh(width);
    Z best=0;
    for(int iter=0;iter<=50;iter++){
        Z mx=0,rat=2*Y,arg=0;
        for(Z r=0;r<width;r++){
            Z z=0,d=dest[r];
            for(Z t=0;t<n0;t++,d+=nstride)z+=Z(ker[r*n0+t])*h[d];
            kh[r]=z;mx=std::max(mx,z);
            if(h[r]){
                Z v=W(z)*Y/(W(h[r])*scale);
                if(v<rat)rat=v,arg=r;
            }
        }
        if(iter>=30 && iter%5==0)
            std::cout<<"integer step "<<iter<<" min "<<rat<<"/"<<Y<<" arg "<<arg<<std::endl;
        if(iter==50 || rat>Y*1003/1000){
            best=rat;
            std::cout<<"final integer step "<<iter<<" min row "<<arg<<std::endl;
            break;
        }
        for(Z r=0;r<width;r++)h[r]=W(kh[r])*scale/mx;
    }
    assert(best>Y && h[0]);
    std::vector<int> depth(width,-1);
    Z live=0,ok=0,small=scale;
    for(Z r=0;r<width;r++)if(h[r]){
        live++;small=std::min(small,h[r]);
        if(safe[r])depth[r]=0,ok++;
    }
    std::cout<<"h0 "<<h[0]<<"; hmin "<<small<<"; safe "<<ok<<" / "<<live<<std::endl;
    int wave=0;
    while(ok<live){
        Z saved=ok;
        for(Z r=0;r<width;r++)if(h[r]&&depth[r]<0){
            Z d=dest[r];
            for(Z t=0;t<n0;t++,d+=nstride)if(ker[r*n0+t]&&depth[d]==wave){
                depth[r]=wave+1;ok++;break;
            }
        }
        assert(ok>saved);
        wave++;
    }
    std::cout<<"all connect within "<<wave<<"; independent ratio "<<best<<"/"<<Y<<std::endl;
}
