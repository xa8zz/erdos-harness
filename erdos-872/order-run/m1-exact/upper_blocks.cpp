#include "upper_pack.hpp"
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <cstdlib>
#include <vector>
#include "upper_high_action.hpp"
#include "product_residual.hpp"

int main(int argc,char**argv){
    if(argc!=2)return 2;
    std::ifstream in(argv[1]);int nf,ng,nt,nr,tail=0;std::string head;std::getline(in,head);
    std::istringstream hs(head);hs>>nf>>ng>>nt>>nr;hs>>tail;
    assert(nf&&ng&&nt&&nr);std::vector<H>f(nf),g(ng),t(nt);Opt opt;
#ifdef M1_CENTROID_RADAR
    using Center=std::array<W,6>;std::vector<Center>fc(nf),gc(ng),tc(nt);
#endif
    for(int i=0;i<nr;i++){
        int j,k,q,r;U u,m;std::array<U,4>a;in>>j>>k>>q>>r>>u>>a[0]>>a[1]>>a[2]>>a[3]>>m;
        add(f[j],r,u,a);add(g[k],r,u,a);add(t[q],r,u,a);f[j].g=k;f[j].t=q;
        if(tail==1||tail==2){
            U v;std::array<U,4>b;in>>v>>b[0]>>b[1]>>b[2]>>b[3];
            for(H*x:{&f[j],&g[k],&t[q]}){
                x->v=std::max(x->v,v);for(int jj=0;jj<r;jj++)x->b[jj]=std::max(x->b[jj],b[jj]);
            }
        }else if((tail==3||tail==6)&&r==2){
            for(int jj=0;jj<5;jj++){U w;in>>w;
                for(H*x:{&f[j],&g[k],&t[q]})x->slack[jj]=std::max(x->slack[jj],w);}
        }
#ifdef M1_CENTROID_RADAR
        for(auto c:{&fc[j],&gc[k],&tc[q]}){
            (*c)[0]+=m;(*c)[1]+=W(m)*u;
            for(int q0=0;q0<r;q0++)(*c)[2+q0]+=W(m)*a[q0];
        }
#endif
        H h;add(h,r,u,a);U w=S;
        for(int mask=1;mask<(1<<r)-1;mask++){opt.n=0;opt.insert(h,mask,Q);opt.order();w=cp(w,opt.get(false));}
        f[j].m+=up(W(m)*w,S);
    }
#ifdef M1_CENTROID_RADAR
    auto center=[](auto&h,auto&c){for(std::size_t j=0;j<h.size();j++){
        h[j].u=c[j][1]/c[j][0];
        for(int k=0;k<h[j].r;k++)h[j].a[k]=c[j][k+2]/c[j][0];
    }};
    center(f,fc);center(g,gc);center(t,tc);
#endif
    int lf=nf,lg=ng,lt=nt,ny=0,nz=0,typed=0;in>>ny>>nz;
    std::vector<int>yp,zp;HighAction hx;
    std::vector<U>mellin;
    if(ny){
        if(ny<0){ny=-ny;in>>typed;}
        hx.profiles=ny*nz;hx.nh=typed+6;hx.group.resize(hx.nh);
        nf+=hx.nh;ng+=hx.nh;nt+=6;f.resize(nf);g.resize(ng);t.resize(nt);
        for(int j=0;j<typed;j++){
            H h;int b;in>>b>>h.r>>h.u>>h.a[0]>>h.a[1]>>h.a[2]>>h.a[3];
            assert(0<=b&&b<6&&h.r>=3&&h.r<=4);h.g=lg+j;h.t=lt+b;hx.group[j]=b;
            h.v=up(Q,h.r+1);for(int k=0;k<h.r;k++)h.b[k]=Q/2;
            f[lf+j]=g[lg+j]=h;
        }
        yp.resize(nf);zp.resize(nt);hx.total.resize(hx.profiles*6);
        if(typed)hx.atom.resize(hx.profiles*hx.nh);
        for(auto&j:yp)in>>j;
        for(auto&j:zp)in>>j;
        for(int k=0;k<hx.profiles;k++){
            for(int j=0;j<6;j++)in>>hx.total[k*6+j];
            if(typed)for(int j=0;j<hx.nh;j++)in>>hx.atom[k*hx.nh+j];
        }
        assert(in);
        U first;
        if(in>>first){
            mellin.resize(nf);mellin[0]=first;
            for(int j=1;j<nf;j++)in>>mellin[j];
            assert(in&&std::all_of(mellin.begin(),mellin.end(),[](U x){return x>0&&x<=S;}));
        }
        for(int j=0;j<6;j++){
            H h;h.r=1;h.a[0]=U(j)*Q/12;h.u=U(11-j)*Q/12;h.g=lg+typed+j;h.t=lt+j;
            h.v=Q-h.a[0];h.b[0]=Q-h.u;
            hx.group[typed+j]=j;f[lf+typed+j]=g[lg+typed+j]=t[lt+j]=h;
        }
        hx.ny=ny;hx.nz=nz;hx.used.resize(nt*ny);
        for(int i=0;i<nf;i++)hx.used[f[i].t*ny+yp[i]]=1;
    }
    constexpr U SA=10000000000;
#ifdef M1_SHORT_UPPER_CELLS
    constexpr U SB=50000;using BCell=std::uint16_t;
#else
    constexpr U SB=1000000000;using BCell=std::uint32_t;
#endif
    int nrows=lg*nt+(ng-lg);
    auto rowidx=[&](int i,int k){return i<lg?i*nt+k:lg*nt+(i-lg);};
    std::vector<std::uint32_t>A(std::size_t(nf)*lf);std::vector<BCell>B(std::size_t(nrows)*lg);
#ifdef _OPENMP
#pragma omp parallel for firstprivate(opt) schedule(dynamic)
#endif
    for(int i=0;i<nf;i++)for(int j=0;j<lf;j++){
        auto&h=f[j];auto&y=f[i];U w=S;int yr=y.r<=2||i>=lf?y.r:1;
        U remains=U(W(h.u)*(y.r<=2||i>=lf?y.u:Q/2)/Q);
        if(tail>=5&&i>=lf)w=complete_high_neighbor(h,y,tail==6);
        else for(int a=0;a<(1<<h.r)-1;a++)for(int b=0;b<(1<<yr);b++){
            opt.n=0;opt.insert(h,a,Q);opt.insert(y,b,h.u);opt.order();
            if(b){
                U bb=opt.get(false);
                if((tail==3||tail==6)&&h.r==2&&a){Opt y0;y0.insert(y,b,Q);y0.order();bb=std::min(bb,normalized(h,a,y0,false));}
                w=cp(w,bb);
            }
            if(tail==2||(tail==1&&!a&&!b)){
                U cap=opt.get(true);if(cap<UINT64_MAX&&remains)w=up(W(w)*cap,W(cap)+remains);
            }
        }
        U v=up(W(w)*h.m,W(MS)*(S/SA));
        if(!mellin.empty())v=up(W(v)*mellin[j],S);
        assert(v<=UINT32_MAX);A[std::size_t(i)*lf+j]=v;
    }
    if(!mellin.empty()){
        for(std::size_t j=0;j<hx.total.size();j++)hx.total[j]=up(W(hx.total[j])*mellin[lf+typed+j%6],S);
        for(std::size_t j=0;j<hx.atom.size();j++)hx.atom[j]=up(W(hx.atom[j])*mellin[lf+j%hx.nh],S);
    }
#ifdef _OPENMP
#pragma omp parallel for firstprivate(opt) schedule(dynamic)
#endif
    for(int row=0;row<nrows;row++)for(int j=0;j<lg;j++){
        int i=row<lg*nt?row/nt:row-lg*nt+lg,k=row<lg*nt?row%nt:0;
        auto&h=g[j];auto&y=g[i];auto&z=t[k];int yr=y.r<=2||i>=lg?y.r:1,zr=z.r<=2?z.r:1;
        bool whole=i<lg&&y.r<=2;
        U sy=U(W(h.u)*(y.r<=2||i>=lg?y.u:Q/2)/Q),sz=whole?U(W(sy)*(z.r<=2?z.u:Q/2)/Q):sy,w=S;
        Unseen unseen(whole?z:y,whole?sy:h.u,whole?(k>=lt||z.r>2):(i<lg||y.r==1));
        if(tail<5||i<lg)for(int a=0;a<(1<<h.r)-1;a++)for(int b=0;b<(1<<yr);b++)for(int cc=0;cc<(whole?1<<zr:1);cc++){
            if(tail>=4&&whole&&!a&&!b)continue;
            opt.n=0;opt.insert(h,a,Q);opt.insert(y,b,h.u);opt.insert(z,cc,sy);opt.order();
            bool paid=tail==2||(tail==1&&!a&&!b);
            bool tightened=(tail==3||tail==6)&&h.r==2&&a;
            Opt rel;
            if(tightened){rel.insert(y,b,Q);rel.insert(z,cc,y.r<=2||i>=lg?y.u:Q/2);rel.order();}
            if(cc&&(!paid||(cc&(cc-1)))){
                U bb=opt.get(false);if(tightened)bb=std::min(bb,normalized(h,a,rel,false));
                w=cp(w,bb);
            }
            else if(cc){
                U bb=opt.get(false);
                if(bb<MAX){
                    U zupper=up(W(up(W(h.v)*y.v,Q))*z.b[__builtin_ctz(unsigned(cc))],Q);
                    U base=Q;
                    if(a||b){
                        base=Q/(1<<h.r);
                        U take=0,max=0;bool feasible=true;std::array<U,8>xx{};int n=0;
                        for(int q=0;q<h.r;q++)if((a>>q)&1)xx[n++]=h.b[q];
                        for(int q=0;q<yr;q++)if((b>>q)&1)xx[n++]=up(W(h.v)*y.b[q],Q);
                        for(int q=0;q<n;q++){take+=xx[q];if(!xx[q])feasible=false;}
                        if(feasible&&take<Q){
                            U slack=Q-take;max=slack;
                            for(int q=0;q<n;q++){U copies=std::max(U(1),(slack+xx[q])/(2*xx[q]));
                                max=std::max(max,copies*(slack-(copies-1)*xx[q]));}
                            base=std::max(base,max);
                        }
                    }
                    w=std::min(w,up(W(w)*(base+zupper)*bb,W(base)*(bb+1)));
                }
            }
            U cap=opt.get(true);
            U next=unseen.extra(w,cap,opt,sz,paid&&!cc);
            if(tightened){
                U ncap=normalized(h,a,rel,true),rr=y.r<=2||i>=lg?y.u:Q/2;
                if(whole)rr=U(W(rr)*(z.r<=2?z.u:Q/2)/Q);
                if(ncap<UINT64_MAX&&rr)next=std::min(next,up(W(w)*ncap,W(ncap)+rr));
            }
            w=next;
        }
        B[std::size_t(row)*lg+j]=up(w,S/SB);
    }
    ProductResidual pr(tail>=4,f,t,lf,lg,lt);U sp=pr.use?ProductResidual::SG:1;
    std::vector<double>v(std::size_t(nf)*nt,1),vv(v.size());
    int steps=std::getenv("M1_WITNESS_STEPS")?std::atoi(std::getenv("M1_WITNESS_STEPS")):26;
    for(int it=0;it<steps;it++){
        auto hh=hx.apply<double>(v,lf,nt);
#ifdef _OPENMP
#pragma omp parallel for schedule(static)
#endif
        for(int i=0;i<nf;i++){
            auto &gr=pr.groups[pr.id[i]];std::vector<double>s(gr.g.size());
            for(int j=0;j<lf;j++)s[gr.which[j]]+=double(A[std::size_t(i)*lf+j])/SA*v[j*nt+f[i].t];
            for(int k=0;k<nt;k++){double z=0;auto b=B.data()+std::size_t(rowidx(f[i].g,k))*lg;
                if(pr.use){auto p=pr.price.data()+std::size_t(k)*(pr.N+2);
                    for(std::size_t j=0;j<gr.g.size();j++)z+=s[j]*b[gr.g[j]]*p[gr.p[j]]/(SB*sp);
                }else for(int j=0;j<lg;j++)z+=s[j]*(double(b[j])/SB);
                if(ny)z+=hh[std::size_t(f[i].t)*hx.profiles+yp[i]*nz+zp[k]]/S;
                vv[i*nt+k]=z;}
        }
        double norm=vv[0];for(auto&x:vv)x/=norm;v.swap(vv);
    }
    std::vector<U>h(v.size());for(std::size_t j=0;j<v.size();j++){
        double z=v[j]*1e8;assert(z>=1&&z<9e18);h[j]=std::llround(z);}
    W massbound=0,highbound=0;
    for(int j=0;j<lf;j++)massbound+=up(W(S)*f[j].m,W(MS)*(S/SA));
    for(int j=0;j<hx.profiles;j++){
        W z=0;for(int k=0;k<6;k++)z+=hx.total[6*j+k];
        highbound=std::max(highbound,z);
    }
    massbound+=up(W(SA)*highbound,S);
    W top=*std::max_element(h.begin(),h.end()),max128=~W(0);
    assert(massbound+1<max128/(W(SB)*sp)/top);
    assert((massbound+1)*1000000000ULL+SA<max128/top);
    int nmore=0;in>>nmore;assert(nmore>=0&&nmore<100);
    std::vector<std::vector<U>>additional(nmore,std::vector<U>(nf));
    for(auto&line:additional){for(auto&x:line){in>>x;assert(x>0&&x<=S);}assert(in);}
    for(int trial=-1;trial<nmore;trial++){
    auto hh=[&](){
        if(trial<0)return hx.apply<W>(h,lf,nt);
        HighAction sc=hx;auto&fac=additional[trial];
        for(std::size_t j=0;j<sc.total.size();j++)sc.total[j]=up(W(sc.total[j])*fac[lf+typed+j%6],S);
        for(std::size_t j=0;j<sc.atom.size();j++)sc.atom[j]=up(W(sc.atom[j])*fac[lf+j%sc.nh],S);
        return sc.apply<W>(h,lf,nt);
    }();
    U bound=0;
#ifdef _OPENMP
#pragma omp parallel for reduction(max:bound)
#endif
    for(int i=0;i<nf;i++){
        auto&gr=pr.groups[pr.id[i]];std::vector<W>ss(gr.g.size());
        for(int j=0;j<lf;j++){
            U a=A[std::size_t(i)*lf+j];if(trial>=0)a=up(W(a)*additional[trial][j],S);
            ss[gr.which[j]]+=W(a)*h[j*nt+f[i].t];}
        for(int k=0;k<nt;k++){
            W q=0;auto b=B.data()+std::size_t(rowidx(f[i].g,k))*lg;
            if(pr.use){auto p=pr.price.data()+std::size_t(k)*(pr.N+2);
                for(std::size_t j=0;j<gr.g.size();j++)q+=ss[j]*b[gr.g[j]]*p[gr.p[j]];
            }else for(int j=0;j<lg;j++)q+=ss[j]*b[j];
            if(ny)q+=(W(SA)*SB*sp/S)*hh[std::size_t(f[i].t)*hx.profiles+yp[i]*nz+zp[k]];
            W n1=(q+SB*sp-1)/(SB*sp);bound=std::max(bound,up(n1*1000000000ULL,W(SA)*h[i*nt+k]));
        }
    }
    if(trial>=0)std::cout<<"additional radius "<<trial+1<<": ";
    std::cout<<"two known future roots "<<nf<<"/"<<ng<<"/"<<nt;
#ifdef M1_CENTROID_RADAR
    std::cout<<", midpoint radar (not a bound): ";
#else
    std::cout<<", directed upper pressure <= ";
#endif
    std::cout<<bound<<"/1000000000\n";
    }
}
