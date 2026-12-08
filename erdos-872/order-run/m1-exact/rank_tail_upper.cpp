#include "upper_pack.hpp"
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif

constexpr U V=100000000000000;
using Arr=std::array<U,8>;
struct TailBox{
    int r;std::array<int,8>n{},j{};
    void corner(int neg,bool high,Arr&av,U&u,Arr&tt)const{
        Arr l{},h{};int b=neg<0?high:!high;
        l[r-1]=Q+U(W(j[r-1]+b)*Q/n[r-1]);h[r-1]=Q+up(W(j[r-1]+b)*Q,n[r-1]);
        for(int k=r-2;k>=0;k--){
            int z=(neg<0||k<neg)?high:!high;
            l[k]=2*Q+U(W(l[k+1]-Q)*(j[k]+z)/n[k]);h[k]=2*Q+up(W(h[k+1]-Q)*(j[k]+z),n[k]);
        }
        U a=Q,z=Q;
        for(int k=0;k<r;k++){
            av[k]=high?up(W(z)*Q,l[k]):U(W(a)*Q/h[k]);
            a=U(W(a)*(l[k]-Q)/l[k]);z=up(W(z)*(h[k]-Q),h[k]);tt[k]=high?h[k]:l[k];
        }
        u=high?z:a;
    }
};

struct Banks{
    Arr lo,hi,a;int r;std::array<U,128>b{},c{};
    void walk(int j,int mask,U p,U room){
        if(j==r){b[mask]=std::max(b[mask],p);c[mask]=std::max(c[mask],U(std::min(W(UINT64_MAX),W(room)*p)));return;}
        assert(j>=0&&j<7&&lo[j]&&a[j]&&room<UINT64_MAX);
        U mx=std::min(room/lo[j],Q/a[j]);
        for(U k=0;k<=mx;k++){
            U s=room>=k*Q?hi[j]:lo[j],nr=room==k*Q?room:s==Q?UINT64_MAX:up(W(room-k*s)*Q,Q-s);
            walk(j+1,mask|(k?1<<j:0),p*std::max(U(1),k),nr);
        }
    }
};

int main(int argc,char**argv){
    int r=argc-2;if(r<5||r>7)return 2;
    std::ifstream in(argv[1]);int d,nz;in>>d>>nz;std::vector<U>g((r+1)*d+1),f(g.size()),m(nz);
    for(int i=d;i<=int((r+1)*d);i++)in>>g[i]>>f[i];
    for(auto&x:m)in>>x;
    assert(in);TailBox box{};box.r=r;U count=1,sub=1;
    for(int k=0;k<r;k++){box.n[k]=std::atoi(argv[2+k]);count*=box.n[k];if(k+1<r)sub*=box.n[k];}
    assert(nz==box.n[r-1]);int threads=1;
#ifdef _OPENMP
    threads=omp_get_max_threads();
#endif
    std::vector<std::array<W,6>>ss(threads);
#ifdef _OPENMP
#pragma omp parallel for firstprivate(box) schedule(dynamic,64)
#endif
    for(U ii=0;ii<count;ii++){
        U k0=ii;for(int k=0;k<r;k++){box.j[k]=k0%box.n[k];k0/=box.n[k];}
        Arr v{},tl{},th{},a{},tmp{};U u,uh,ah;
        box.corner(-1,false,v,u,tl);box.corner(-1,true,v,uh,th);
        for(int k=0;k<r;k++){box.corner(k,false,v,uh,tmp);a[k]=v[k];}
        box.corner(0,true,v,uh,tmp);ah=v[0];
        U mass=up(W(m[box.j[r-1]])*f[W(tl[0])*d/Q],V);
        for(int k=1;k<r-1;k++)mass=up(W(mass)*g[up(W(th[k])*d,Q)],V);
        mass=up(W(mass)*(MS/V),sub);
        U w=S;Banks bk{};bool exact=std::getenv("M1_TAIL_BANKS");
        if(exact){bk.r=r;bk.a=a;for(int j=0;j<r;j++){bk.lo[j]=U(W(Q)*Q/th[j]);bk.hi[j]=up(W(Q)*Q,tl[j]);}bk.walk(0,0,1,Q);}
        for(int mask=0;mask<(1<<r)-1;mask++){
            Opt opt;for(int k=0;k<r;k++)if((mask>>k)&1)opt.x[opt.n++]=a[k];
            opt.order();if(mask)w=cp(w,std::min(opt.get(false),exact?bk.b[mask]:UINT64_MAX));
            U cap=opt.get(true),v=w;if(cap<UINT64_MAX&&u)v=up(W(w)*cap,W(cap)+u);
            if(exact&&bk.c[mask]<UINT64_MAX)v=std::min(v,up(W(w)*bk.c[mask],W(bk.c[mask])+Q));
            w=v;
        }
        int t=0;
#ifdef _OPENMP
        t=omp_get_thread_num();
#endif
        int lo=std::min(U(5),12*a[0]/Q),hi=std::min(U(5),up(12*ah,Q)-1);
        for(int j=lo;j<=hi;j++)ss[t][j]+=W(mass)*w;
    }
    for(int j=0;j<6;j++){W z=0;for(const auto&s:ss)z+=s[j];std::cout<<up(z,MS)<<" ";}
    std::cout<<"\n";
}
