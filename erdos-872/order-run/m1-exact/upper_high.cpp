#include "upper_pack.hpp"
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
#include "relative_pack.hpp"

int main(int argc,char**argv){
    if(argc<3||argc>6)return 2;
    std::ifstream in(argv[1]),pf(argv[2]);int n0,np;in>>n0;pf>>np;
    bool typed=argc>=4,relative=argc>=5;std::vector<H>h,p(np),ax(np),types;std::vector<Relative>rel;
    std::vector<int>lo,hi,groups;std::vector<std::array<int,6>>ids;
    bool clipped=std::getenv("M1_HIGH_CLIP_LARGEST");
    std::vector<std::array<U,6>>binmass;
    std::map<std::pair<int,int>,int>cls;
    for(auto&y:p)pf>>y.r>>y.a[0]>>y.a[1]>>y.u;
    if(argc==6){std::ifstream aa(argv[5]);int n;aa>>n;assert(n==np);
        for(auto&y:ax)aa>>y.r>>y.a[0]>>y.b[0]>>y.a[1]>>y.b[1];
        assert(aa);}
    for(int i=0;i<n0;i++){
        H x;U c,v,ah=0,m;in>>c>>x.u>>v;
#ifdef M1_HIGH_CENTER
        x.u=(x.u+v)/2;
#endif
        for(int j=0;j<4;j++){
            U a,b;in>>a>>b;
#ifdef M1_HIGH_CENTER
            a=(a+b)/2;
#endif
            if(b)x.a[x.r++]=a;
            if(!j)ah=b;
        }
        in>>m;
        Relative par;
        if(relative)for(int j=0;j<x.r;j++)in>>par.lo[j]>>par.hi[j];
        std::array<U,6>bins{};if(clipped)for(auto&z:bins)in>>z;
        if(x.r<3)continue;
        if(relative)rel.push_back(par);
        if(clipped)binmass.push_back(bins);
#ifdef M1_HIGH_CENTER
        U tot=0;for(int j=0;j<x.r;j++)tot+=x.a[j];
        for(int j=0;j<x.r;j++)x.a[j]=W(x.a[j])*(Q-x.u)/tot;
        ah=x.a[0]+1;
#endif
        x.m=m;lo.push_back(std::min(U(5),12*x.a[0]/Q));hi.push_back(std::min(U(5),(12*ah+Q-1)/Q-1));h.push_back(x);
        std::array<int,6>idx{};
        for(int j=lo.back();j<=hi.back();j++){
            if(!typed){idx[j]=j;continue;}
            auto [it,ins]=cls.emplace(std::pair{j,int(c)},cls.size());
            if(ins){types.emplace_back();groups.push_back(j);}
            idx[j]=it->second;auto vals=x.a;vals[0]=std::max(vals[0],Q*j/12);
            add(types[idx[j]],x.r,x.u,vals);
        }
        ids.push_back(idx);
    }
    assert(in&&pf);
    int ns=typed?types.size():6;std::vector<std::vector<U>>rows(np,std::vector<U>(ns));
    if(typed){
        std::cout<<ns<<"\n";
        for(int j=0;j<ns;j++){const auto&g=types[j];std::cout<<groups[j]<<" "<<g.r<<" "<<g.u;
            for(int q=0;q<4;q++)std::cout<<" "<<(q<g.r?g.a[q]:0);
            std::cout<<"\n";}
    }
    if(relative){
        int ncpu=1;
#ifdef _OPENMP
        ncpu=omp_get_max_threads();
#endif
        std::vector<std::vector<W>>ss(ncpu,std::vector<W>(np*ns));
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic,48)
#endif
        for(std::size_t i=0;i<h.size();i++){
            int thr=0;
#ifdef _OPENMP
            thr=omp_get_thread_num();
#endif
            Relative::List l;rel[i].walk(h[i],l,0,0,1,Q);
            for(int k=0;k<np;k++){
                U w=Relative::price(p[k],h[i].r,l,ax[k]);
                for(int j=lo[i];j<=hi[i];j++)ss[thr][k*ns+ids[i][j]]+=W(clipped?binmass[i][j]:h[i].m)*w;
            }
        }
        for(int k=0;k<np;k++)for(int j=0;j<ns;j++){
            W v=0;for(const auto&s:ss)v+=s[k*ns+j];rows[k][j]=up(v,MS);
        }
    }else{
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic)
#endif
    for(int k=0;k<np;k++){
        auto&y=p[k];std::vector<W>tot(ns);Opt opt;
        for(std::size_t i=0;i<h.size();i++){
            auto&x=h[i];U v=U(W(x.u)*y.u/Q),w=S;
#ifdef M1_STANDARD_HIGH_ROUNDING
            for(int a=0;a<(1<<x.r)-1;a++)for(int b=0;b<(1<<y.r);b++){
                opt.n=0;opt.insert(x,a,Q);opt.insert(y,b,x.u);opt.order();
                if(a||b)w=cp(w,opt.get(false));
                U cap=opt.get(true);if(cap<UINT64_MAX&&v)w=up(W(w)*cap,W(cap)+v);
            }
#else
            for(int a=0;a<(1<<x.r)-1;a++){
                U single=S,inv=0,c0=0;
                for(int b=0;b<(1<<y.r);b++){
                    opt.n=0;opt.insert(x,a,Q);opt.insert(y,b,x.u);opt.order();
                    if(a||b){
                        U cnt=opt.get(false);
                        if(b&&!(b&(b-1))){single=cp(single,cnt);if(cnt<MAX)inv+=up(S,cnt);}
                        else w=cp(w,cnt);
                    }
                    U cap=opt.get(true);
                    if(!b){
                        c0=cap;
                        if(cap<UINT64_MAX&&v){single=up(W(single)*cap,W(cap)+v);inv+=up(W(S)*v,cap);}
                    }else if(cap<UINT64_MAX&&v)w=up(W(w)*cap,W(cap)+v);
                }
                if(c0<UINT64_MAX){
                    U tot=U(W(S)*x.u/c0);
                    if(tot>inv)single=up(W(single)*S*S,W(S)*S+W(tot-inv)*single);
                }
                w=up(W(w)*single,S);
            }
#endif
            for(int j=lo[i];j<=hi[i];j++)tot[ids[i][j]]+=W(clipped?binmass[i][j]:x.m)*w;
        }
        for(int i=0;i<ns;i++)rows[k][i]=up(tot[i],MS);
    }
    }
    for(auto r:rows){for(auto v:r)std::cout<<v<<" ";std::cout<<"\n";}
}
