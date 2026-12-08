#include "upper_pack.hpp"
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>

int main(int argc,char**argv){
    if(argc!=2)return 2;
    std::ifstream in(argv[1]);int nf,ng,nt,nr;in>>nf>>ng>>nt>>nr;
    assert(nf&&ng&&nt&&nr);std::vector<H>f(nf),g(ng),t(nt);Opt opt;
    for(int i=0;i<nr;i++){
        int j,k,q,r;U u,m;std::array<U,4>a;in>>j>>k>>q>>r>>u>>a[0]>>a[1]>>a[2]>>a[3]>>m;
        add(f[j],r,u,a);add(g[k],r,u,a);add(t[q],r,u,a);f[j].g=k;f[j].t=q;
        H h;add(h,r,u,a);U w=S;
        for(int mask=1;mask<(1<<r)-1;mask++){opt.n=0;opt.insert(h,mask,Q);opt.order();w=cp(w,opt.get(false));}
        f[j].m+=up(W(m)*w,S);
    }
    int lf=nf,lg=ng,lt=nt,ny=0,nz=0;in>>ny>>nz;
    std::vector<int>yp,zp;std::vector<U>high;
    std::vector<U>mellin;
    if(ny){
        nf+=6;ng+=6;nt+=6;f.resize(nf);g.resize(ng);t.resize(nt);
        yp.resize(nf);zp.resize(nt);high.resize(ny*nz*6);
        for(auto&j:yp)in>>j;
        for(auto&j:zp)in>>j;
        for(auto&j:high)in>>j;
        assert(in);
        U first;
        if(in>>first){
            mellin.resize(nf);mellin[0]=first;
            for(int j=1;j<nf;j++)in>>mellin[j];
            assert(in);
        }
        for(int j=0;j<6;j++){
            H h;h.r=1;h.a[0]=U(j)*Q/12;h.u=U(11-j)*Q/12;h.g=lg+j;h.t=lt+j;
            f[lf+j]=g[lg+j]=t[lt+j]=h;
        }
    }
    constexpr U SA=10000000000,SB=1000000000;
    std::vector<std::uint32_t>A(std::size_t(nf)*lf),B(std::size_t(ng)*lg*nt);
#ifdef _OPENMP
#pragma omp parallel for firstprivate(opt) schedule(dynamic)
#endif
    for(int i=0;i<nf;i++)for(int j=0;j<lf;j++){
        auto&h=f[j];auto&y=f[i];U w=S;int yr=y.r<=2?y.r:1;
        for(int a=0;a<(1<<h.r)-1;a++)for(int b=1;b<(1<<yr);b++){
            opt.n=0;opt.insert(h,a,Q);opt.insert(y,b,h.u);opt.order();w=cp(w,opt.get(false));
        }
        U v=up(W(w)*h.m,W(MS)*(S/SA));
        if(!mellin.empty())v=up(W(v)*mellin[j],S);
        assert(v<=UINT32_MAX);A[std::size_t(i)*lf+j]=v;
    }
    if(!mellin.empty())for(std::size_t j=0;j<high.size();j++)high[j]=up(W(high[j])*mellin[lf+j%6],S);
#ifdef _OPENMP
#pragma omp parallel for collapse(2) firstprivate(opt) schedule(dynamic)
#endif
    for(int i=0;i<ng;i++)for(int k=0;k<nt;k++)for(int j=0;j<lg;j++){
        auto&h=g[j];auto&y=g[i];auto&z=t[k];int yr=y.r<=2?y.r:1,zr=z.r<=2?z.r:1;
        bool whole=i<lg&&y.r<=2;
        U sy=U(W(h.u)*(y.r<=2?y.u:Q/2)/Q),sz=whole?U(W(sy)*(z.r<=2?z.u:Q/2)/Q):sy,w=S;
        for(int a=0;a<(1<<h.r)-1;a++)for(int b=0;b<(1<<yr);b++)for(int cc=0;cc<(whole?1<<zr:1);cc++){
            opt.n=0;opt.insert(h,a,Q);opt.insert(y,b,h.u);opt.insert(z,cc,sy);opt.order();
            if(cc)w=cp(w,opt.get(false));
            U cap=opt.get(true);
            if(cap<UINT64_MAX&&sz)w=up(W(w)*cap,W(cap)+sz);
        }
        B[(std::size_t(i)*nt+k)*lg+j]=up(w,S/SB);
    }
    std::vector<double>v(std::size_t(nf)*nt,1),vv(v.size());
    for(int it=0;it<26;it++){
#ifdef _OPENMP
#pragma omp parallel for schedule(static)
#endif
        for(int i=0;i<nf;i++){
            std::vector<double>s(lg);
            for(int j=0;j<lf;j++)s[f[j].g]+=double(A[std::size_t(i)*lf+j])/SA*v[j*nt+f[i].t];
            for(int k=0;k<nt;k++){double z=0;auto b=B.data()+(std::size_t(f[i].g)*nt+k)*lg;
                for(int j=0;j<lg;j++)z+=s[j]*(double(b[j])/SB);
                if(ny)for(int j=0;j<6;j++)z+=double(high[(yp[i]*nz+zp[k])*6+j])/S*v[(lf+j)*nt+f[i].t];
                vv[i*nt+k]=z;}
        }
        double norm=vv[0];for(auto&x:vv)x/=norm;v.swap(vv);
    }
    std::vector<U>h(v.size());for(std::size_t j=0;j<v.size();j++){h[j]=std::llround(v[j]*1e8);assert(h[j]);}
    U bound=0;
#ifdef _OPENMP
#pragma omp parallel for reduction(max:bound)
#endif
    for(int i=0;i<nf;i++){
        std::vector<W>ss(lg);
        for(int j=0;j<lf;j++)ss[f[j].g]+=W(A[std::size_t(i)*lf+j])*h[j*nt+f[i].t];
        for(int k=0;k<nt;k++){
            W q=0;auto b=B.data()+(std::size_t(f[i].g)*nt+k)*lg;for(int j=0;j<lg;j++)q+=ss[j]*b[j];
            if(ny)for(int j=0;j<6;j++)q+=W(SA*SB/S)*high[(yp[i]*nz+zp[k])*6+j]*h[(lf+j)*nt+f[i].t];
            W n1=(q+SB-1)/SB;bound=std::max(bound,up(n1*1000000000ULL,W(SA)*h[i*nt+k]));
        }
    }
    std::cout<<"two known future roots "<<nf<<"/"<<ng<<"/"<<nt<<", directed upper pressure <= "<<bound<<"/1000000000\n";
}
