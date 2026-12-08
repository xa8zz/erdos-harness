#include "upper_pack.hpp"
#include <fstream>
#include <iostream>
#include <vector>

int main(int argc,char**argv){
    if(argc!=3)return 2;
    std::ifstream in(argv[1]),pf(argv[2]);int n0,np;in>>n0;pf>>np;
    std::vector<H>h,p(np);std::vector<int>lo,hi;std::vector<std::array<U,6>>rows(np);
    for(auto&y:p)pf>>y.r>>y.a[0]>>y.a[1]>>y.u;
    for(int i=0;i<n0;i++){
        H x;U c,v,ah=0,m;in>>c>>x.u>>v;
        for(int j=0;j<4;j++){
            U a,b;in>>a>>b;if(b)x.a[x.r++]=a;
            if(!j)ah=b;
        }
        in>>m;if(x.r<3)continue;
        x.m=m;lo.push_back(std::min(U(5),12*x.a[0]/Q));hi.push_back(std::min(U(5),(12*ah+Q-1)/Q-1));h.push_back(x);
    }
    assert(in&&pf);
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic)
#endif
    for(int k=0;k<np;k++){
        auto&y=p[k];std::array<W,6>tot{};Opt opt;
        for(std::size_t i=0;i<h.size();i++){
            auto&x=h[i];U v=U(W(x.u)*y.u/Q),w=S;
            for(int a=0;a<(1<<x.r)-1;a++)for(int b=0;b<(1<<y.r);b++){
                opt.n=0;opt.insert(x,a,Q);opt.insert(y,b,x.u);opt.order();
                if(a||b)w=cp(w,opt.get(false));
                U cap=opt.get(true);if(cap<UINT64_MAX&&v)w=up(W(w)*cap,W(cap)+v);
            }
            for(int j=lo[i];j<=hi[i];j++)tot[j]+=W(x.m)*w;
        }
        for(int i=0;i<6;i++)rows[k][i]=up(tot[i],MS);
    }
    for(auto r:rows){for(auto v:r)std::cout<<v<<" ";std::cout<<"\n";}
}
