#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using I=int64_t;
using W=__int128;
constexpr I Q=1000000000000LL,D=1LL<<30;
I fl(W a,W b){assert(a>=0&&b>0);return I(a/b);}
I ce(W a,W b){assert(a>=0&&b>0);return I((a+b-1)/b);}
I rnd(W a,W b,bool u){return u?ce(a,b):fl(a,b);}
I qmul(I a,I b,bool u){return rnd(W(a)*b,Q,u);}
I dmul(I a,I b,bool u){return rnd(W(a)*b,D,u);}
struct B {I l,h;};
B frac(I a,I b){return {fl(W(a)*D,b),ce(W(a)*D,b)};}
B times(B a,B b){return {dmul(a.l,b.l,false),dmul(a.h,b.h,true)};}
B complement(B a){return {D-a.h,D-a.l};}
B divb(B a,B b){return {fl(W(a.l)*D,b.h),ce(W(a.h)*D,b.l)};}
constexpr int MaxF=16;
struct Shape{
    I f[MaxF];int n=0;
    void add(I x){assert(x>=0&&n<MaxF);if(x)f[n++]=x;}
};
I price_known(const I* x,int n,I total) {
    I R=D,k=0,small=D,next=D;
    for(int j=0;j<n;++j){
        if(x[j]>D-total)R-=x[j];
        else {++k;if(x[j]<=small){next=small;small=x[j];}else next=std::min(next,x[j]);}
    }
    if(!k)return Q;
    if(k==1)return Q/(R/small);
    if(small+next>D-total)return Q/(1+(D-total)/small);
    I g=Q;
    for(int j=0;j<n;++j)if(x[j]<=D-total)g=fl(W(g)*k*x[j],R);
    return g;
}
I g_smooth(const I* a,int k,bool u){
    I g=Q;for(int j=0;j<k;++j)g=rnd(W(g)*k*a[j],D,u);return g;
}
struct Eval {
    int K,heads,N;
    const I* a;
    const I* upper;
    I g[MaxF];
    I v=Q;
    void rec(int at,int n,int h,I total){
        for(int j=at;j<N;++j){
            int nh=h+(j<heads);if(nh==heads)continue;
            int k=n+1;I t=total+a[j];g[n]=a[j];
            I p=upper?price_known(g,k,t):g_smooth(g,k,false);
            v=ce(W(v)*Q,Q+p);
            if(k<K)rec(j+1,k,nh,t);
        }
    }
    void ratio(int at,int n,int h,I total){
        for(int j=at;j<N;++j){
            int nh=h+(j<heads);if(nh==heads||!a[j])continue;
            int k=n+1;I t=total+a[j];g[n]=a[j];g[MaxF/2+n]=upper[j];
            I x=price_known(g,k,t),y=k<=K?g_smooth(g+MaxF/2,k,true):0;
            if(x>y)v=ce(W(v)*(Q+y),Q+x);
            ratio(j+1,k,nh,t);
        }
    }
};
// Every child's largest normalized atom lies in [lo,hi]. Prime class
// has lo>=1/2; for high-rank composite class second atom <=(1-lo)/2.
struct Profile {I lo,hi;bool high;I l2=0,h2=0,wl=0,wh=D;bool two=false,half=false;};
struct P {Shape packed; B known;};
P packed_child(Profile g,B u){
    // Rounding cap upwards can only concentrate more.
    I lead=dmul(u.l,g.hi,true);
    I capNorm=g.hi;
    if(g.high)capNorm=std::min(capNorm,(D-g.lo+1)/2);
    capNorm=std::max(capNorm,D/8);
    I cap=dmul(u.l,capNorm,true);
    P z; z.packed.add(lead);
    for(I rem=u.l-lead;rem>0;rem-=cap)z.packed.add(std::min(rem,cap));
    z.known=times(u,{g.lo,g.hi});
    return z;
}
struct ChartTail{
    std::array<std::array<I,3>,4> corners;
    std::array<B,6> prep;
};
struct Coeff {
    I val[128];
};
Coeff subset_slack(const ChartTail& chart,int heads,I tail){
    Coeff s{};
    for(int j=0;j<4;++j){
        I x=0;
        for(auto z:chart.corners)x=std::max(x,(j&1?z[0]:0)+(j&2?z[1]:0)+dmul(z[2],tail,true));
        s.val[j]=std::min(x,D);
    }
    for(int k=2;k<heads;++k){
        B h=chart.prep[k];
        for(int j=(1<<k)-1;j>=0;--j){
            I x=s.val[j];
            s.val[2*j]=dmul(D-h.l,x,true);
            s.val[2*j+1]=h.h+dmul(D-h.h,x,true);
        }
    }
    return s;
}
I offer_with_slack(const I* x,int n,I total,I slack){
    slack=std::min(slack,D-total);
    I R=D,k=0,small=D,next=D;
    for(int j=0;j<n;++j){
        if(x[j]>slack)R-=x[j];
        else{++k;if(x[j]<=small){next=small;small=x[j];}else next=std::min(next,x[j]);}
    }
    if(!k)return Q;
    if(k==1 || small+next>slack)return Q/(1+slack/small);
    I g=Q;
    for(int j=0;j<n;++j)if(x[j]<=slack)g=fl(W(g)*k*x[j],R);
    return g;
}
I known_product(const Shape& a,int heads,const Coeff* slacks=nullptr){
    I o=Q,x[8];
    auto rec=[&](auto&& self,int at,int n,int h,I t,int mask)->void{
        int headmask=(1<<heads)-1;
        for(int j=at;j<a.n;++j){
            int nh=h+(j<heads);if(nh==heads||!a.f[j])continue;
            int k=n+1,nmask=mask|(1<<j);I tt=t+a.f[j];x[n]=a.f[j];
            I g;
            if(slacks){
                const Coeff& ss=slacks[nmask>>heads];
                g=offer_with_slack(x,k,tt,ss.val[headmask^(nmask&headmask)]);
            }else g=price_known(x,k,tt);
            o=ce(W(o)*Q,Q+g);
            self(self,j+1,k,nh,tt,nmask);
        }
    };
    rec(rec,0,0,0,0,0);return o;
}
I mixed_product(const Shape& a,int heads,int known,int K,I start,bool locks,int min_unk=1){
    I o=start,x[16];
    auto rec=[&](auto&& self,int at,int n,int h,int actual,I t)->void{
        for(int j=at;j<a.n;++j){
            int nh=h+(j<heads);if(nh==heads||!a.f[j])continue;
            int k=n+1,nk=actual+(j<known);I tt=t+(j<known?a.f[j]:0);x[n]=a.f[j];
            if(nk+min_unk<=k){
                I R=D;int d=k;
                if(locks)for(int i=0;i<nk;++i)if(x[i]>D-tt){R-=x[i];--d;}
                I g=Q;
                if(d==k)for(int i=0;i<k;++i)g=fl(W(g)*d*x[i],D);
                else for(int i=0;i<k;++i)if(i>=nk||x[i]<=D-tt)g=fl(W(g)*d*x[i],R);
                o=ce(W(o)*Q,Q+g);
            }
            if(k<K)self(self,j+1,k,nh,nk,tt);
        }
    };
    rec(rec,0,0,0,0,0);return o;
}
Shape upper_heads(const std::array<B,6>& f,int heads,B u){
    Shape a;
    I A=D-u.l,high=0,prev=0;
    I lastHi=f[heads-1].h+u.h-u.l;
    for(int k=1;k<heads;++k){
        I high1=high+f[k-1].h,high2=high+lastHi;
        I low1=0,low2=0;
        for(int j=k;j<heads;++j)low1+=f[j].l;
        for(int j=k-1;j<heads-1;++j)low2+=f[j].l;
        I cum=std::max(prev,std::max(std::min(high1,A-low1),std::min(high2,A-low2)));
        a.f[k-1]=cum-prev;prev=cum;high=high1;
    }
    a.f[heads-1]=A-prev;a.n=heads;
    return a;
}
I price_two(const std::array<B,6>& f,int heads,B u,Profile p,int K,const ChartTail& chart,const Coeff& sl,int q=1){
    Shape a=upper_heads(f,heads,u),real;
    int nk=heads+1+p.two;
    I l1=dmul(u.l,p.lo,false),l2=dmul(u.l,p.l2,false);
    I share=dmul(u.l,p.wl,false),whole=dmul(u.h,p.wh,true);
    I leadHi=dmul(u.h,p.hi,true),secondHi=dmul(u.h,p.h2,true);
    I lead=std::min(u.l-share,std::max(leadHi+whole-share,secondHi));
    a.f[heads]=p.two?lead:u.l-share;
    if(p.two)a.f[heads+1]=u.l-share-lead;
    a.n=real.n=nk;
    for(int j=0;j<heads;++j)real.f[j]=f[j].l;
    real.f[heads]=l1;
    if(p.two)real.f[heads+1]=l2;
    Coeff co[4];co[0]=sl;co[1]=subset_slack(chart,heads,D-p.lo);
    if(p.two){co[2]=subset_slack(chart,heads,D-p.l2);co[3]=subset_slack(chart,heads,p.wh);}
    I exact=known_product(real,heads,co);
    if(!share)return exact;
    I cap=share;
    if(p.high||p.half)cap=std::min(cap,(share+1)/2);
    if(!p.two)cap=std::min(cap,ce(W(share)*p.hi,p.wl));
    cap=std::max(cap,ce(share,8));
    for(I prev=0,j=1;prev<share;++j){
        I cum=std::min(share,prev+cap);
        if(j<q)cum=std::min(cum,(share+prev+1)/2);
        a.add(cum-prev);real.add(cum-prev);prev=cum;
    }
    I x=mixed_product(a,heads,nk,K,exact,false),y=mixed_product(real,heads,nk,K,exact,true);
    return std::min(x,y);
}
I price_known_ceil(const I* x,int n,I total){
    if(total>=D)return Q;
    I R=D,k=0,small=D,next=D;
    for(int j=0;j<n;++j){
        if(x[j]>D-total)R-=x[j];
        else{++k;if(x[j]<=small){next=small;small=x[j];}else next=std::min(next,x[j]);}
    }
    if(!k)return Q;
    if(k==1||small+next>D-total)return ce(Q,1+(D-total)/small);
    I g=Q;
    for(int j=0;j<n;++j)if(x[j]<=D-total)g=ce(W(g)*k*x[j],R);
    return std::min(g,Q);
}
I dirprod(const Shape& a,int heads,int known,int K,I start,bool lock,bool upper,bool mixed){
    I out=start,x[MaxF];
    auto rec=[&](auto&& self,int at,int n,int h,int actual,I t)->void{
        for(int j=at;j<a.n;++j){
            int nh=h+(j<heads);if(nh==heads||!a.f[j])continue;
            int k=n+1,nk=actual+(j<known);I tt=t+(j<known?a.f[j]:0);x[n]=a.f[j];
            if(mixed?(nk<k):(nk==k)){
                I g=Q;
                if(!mixed)g=upper?price_known(x,k,tt):price_known_ceil(x,k,tt);
                else{
                    I R=D;int d=k;
                    if(lock)for(int i=0;i<nk;++i)if(x[i]>D-tt){R-=x[i];--d;}
                    for(int i=0;i<k;++i)if(!lock||i>=nk||x[i]<=D-tt)g=rnd(W(g)*d*x[i],R,!upper);
                    g=std::min(g,Q);
                }
                out=rnd(W(out)*Q,Q+g,upper);
            }
            if(k<K)self(self,j+1,k,nh,nk,tt);
        }
    };
    rec(rec,0,0,0,0,0);return out;
}
I point_surrogate(const std::array<B,6>& f,int heads,B u,Profile p,int K,bool upper){
    I uu=upper?u.l:u.h;
    Shape known,major;
    for(int j=0;j<heads;++j){known.f[j]=major.f[j]=upper?f[j].l:f[j].h;}
    known.f[heads]=dmul(uu,p.lo,!upper);major.f[heads]=dmul(uu,p.hi,!upper);
    known.n=major.n=heads+1;
    I o=dirprod(known,heads,known.n,known.n,Q,false,upper,false);
    I cap=p.hi;if(p.high)cap=std::min(cap,(D-p.lo+1)/2);
    cap=std::max(cap,D/8);
    for(I rem=D-p.hi;rem>0;rem-=cap){
        I g=dmul(uu,std::min(rem,cap),!upper);known.add(g);major.add(g);
    }
    I v=dirprod(major,heads,heads+1,K,o,false,upper,true);
    I w=dirprod(known,heads,heads+1,K,o,true,upper,true);
    return std::min(v,w);
}
I rate(I a,I t){
    if(!t)return a;
    I yl=dmul(t,a,false),yh=dmul(t,a,true);
    I f=fl(W(2)*a*Q,2*Q+yh),r=fl(W(yl)*Q,2*Q+yl);
    return f+fl(W(f)*qmul(r,r,false),3*Q);
}
I exp_recip(I x){
    I t=Q,sum=Q;
    for(int k=1;k<=8;++k){t=fl(W(t)*x,W(Q)*k);sum+=t;}
    return ce(W(Q)*Q,sum);
}
I upgraded_families(const Shape& a,int heads,int known,int K,I exact,const Coeff* co,I cap,I W0){
    I g=exact;
    for(int S=0;S<(1<<known);++S){
        int hmask=(1<<heads)-1;
        if((S&hmask)==hmask||__builtin_popcount(unsigned(S))+1>K)continue;
        I L[MaxF],t=0;int n=0;
        bool positive=true;
        for(int j=0;j<known;++j)if((S>>j)&1){t+=a.f[j];L[n++]=a.f[j];if(!a.f[j])positive=false;}
        if(!positive)continue;
        I R0=D;int k0=1;
        for(int j=0;j<n;++j){if(L[j]>D-t)R0-=L[j];else ++k0;}
        auto coeff=[&](I slack){
            I R=D;int k=1;
            for(int j=0;j<n;++j){if(L[j]>slack)R-=L[j];else ++k;}
            I v=fl(W(Q)*k*D,R);
            for(int j=0;j<n;++j)if(L[j]<=slack)v=fl(W(v)*k*L[j],R);
            return v;
        };
        I s=std::min(D-t,co[S>>heads].val[hmask^(S&hmask)]);
        I A0=coeff(s),m=D,M=0;
        for(int j=0;j<n;++j)if(L[j]<=s){m=std::min(m,L[j]);M=std::max(M,L[j]);}
        I rho=rate(A0,cap);
        if(M && s>=m){
            I bp=(s-m+1)/2;
            if(bp<cap)rho=std::max(rho,std::min(rate(A0,bp),rate(fl(W(Q)*D,s),cap)));
            I bl=s-M;
            if(bl<cap&&M>0)rho=std::max(rho,std::min(rate(A0,bl),rate(coeff(M-1),cap)));
        }
        I v=exp_recip(dmul(W0,rho,false)),w=Q;
        for(int j=known;j<a.n;++j){
            I p=Q;
            for(int i=0;i<n;++i)if(L[i]<=D-t)p=fl(W(p)*k0*L[i],R0);
            p=fl(W(p)*k0*a.f[j],R0);
            w=ce(W(w)*Q,Q+p);
        }
        g=qmul(g,std::min(v,w),true);
    }
    return g;
}
I priceN(const std::array<B,6>& f,int heads,B u,Profile prof,int K,int mode,const ChartTail* chart=nullptr,const Coeff* sl=nullptr){
    if(mode==8||mode==11){assert(chart&&sl);return price_two(f,heads,u,prof,K,*chart,*sl,mode==11?4:1); }
    Shape a=upper_heads(f,heads,u),b;
    auto p=packed_child(prof,u);
    for(int j=0;j<p.packed.n;++j)a.add(p.packed.f[j]);
    bool whole_unknown=mode>=7&&prof.lo==0&&prof.hi==D;
    Shape maj=a,real;
    real.n=heads+!whole_unknown;
    for(int j=0;j<heads;++j){real.f[j]=f[j].l;b.f[j]=f[j].h;}
    real.f[heads]=p.known.l;b.f[heads]=p.known.h;
    b.n=heads+1;
    if(mode>=3){
        I exact;Coeff co[2];
        if(mode>=6){
            assert(chart&&sl);
            co[0]=*sl;co[1]=subset_slack(*chart,heads,D-prof.lo);
            exact=known_product(real,heads,co);
        }else exact=known_product(real,heads);
        if(!u.l)return exact;
        I fct=mixed_product(maj,heads,heads+!whole_unknown,K,exact,false);
        if(mode==3)return fct;
        I capNorm=std::max<I>(D/8,prof.hi);
        if(prof.high)capNorm=std::max<I>(D/8,std::min(prof.hi,(D-prof.lo+1)/2));
        I cap=dmul(u.l,capNorm,true),rem=whole_unknown?u.l:dmul(u.l,D-prof.hi,false);
        I mass=rem;
        cap=std::min(rem,cap);
        while(rem>0){real.add(std::min(rem,cap));rem-=cap;}
        I loc=mixed_product(real,heads,heads+!whole_unknown,K,exact,true);
        if(mode==10&&mass>0){
            I upd=upgraded_families(real,heads,heads+1,K,exact,co,cap,mass);
            loc=std::min(loc,mixed_product(real,heads,heads+1,K,upd,true,2));
        }
        if(mode==4)return loc;
        return std::min(fct,loc);
    }
    Eval sm{K,heads,a.n,a.f,nullptr};sm.rec(0,0,0,0);
    a=real;
    if(mode==1)return sm.v;
    Eval rat{K,heads,a.n,a.f,b.f};rat.v=sm.v;rat.ratio(0,0,0,0);
    Eval dir{16,heads,a.n,a.f,b.f};
    if(mode==2)return rat.v;
    I capNorm=std::max<I>(D/8,prof.hi);
    if(prof.high)capNorm=std::max<I>(D/8,std::min(prof.hi,(D-prof.lo+1)/2));
    I cap=dmul(u.l,capNorm,true);
    I rem=dmul(u.l,D-prof.hi,false);
    while(rem>0){a.add(std::min(rem,cap));rem-=cap;}
    auto dfs=[&](auto&& self,int at,int n,int h,I t,bool known)->void{
        for(int j=at;j<a.n;++j){
            int nh=h+(j<heads);if(nh==heads||(!a.f[j]))continue;
            int k=n+1;I tt=t+a.f[j];dir.g[n]=a.f[j];bool nk=known&&(j<=heads);
            I gg=nk?price_known(dir.g,k,tt):k<=K?g_smooth(dir.g,k,false):0;
            dir.v=ce(W(dir.v)*Q,Q+gg);
            if(nk||k<K)self(self,j+1,k,nh,tt,nk);
        }
    };
    dfs(dfs,0,0,0,0,true);
    return std::min(rat.v,dir.v);
}

B add_head(B a, B coeff, const std::vector<B>& ax,int np,B wid,int m){
    I wl=qmul(coeff.l,ax[(D-a.h)*np/D+!!((D-a.h)*np%D)].l,false);
    I wh=qmul(coeff.h,ax[(D-a.l)*np/D].h,true);
    return {fl(W(wl)*wid.l,W(a.h)*m),ce(W(wh)*wid.h,W(a.l)*m)};
}

#include "align.hpp"
int main(int argc,char**argv){
    assert(argc>=2);
    if(std::string(argv[1])=="--probe"){
        int rank,K,mode;
        while(std::cin>>rank>>K>>mode){
            B u;Profile prof;std::array<B,6> fs;
            for(int i=0;i<rank;++i)std::cin>>fs[i].l>>fs[i].h;
            std::cin>>u.l>>u.h>>prof.lo>>prof.hi>>prof.high;
            if(mode==8||mode==11)std::cin>>prof.l2>>prof.h2>>prof.wl>>prof.wh>>prof.two>>prof.half;
            ChartTail chart;
            Coeff sl;
            if(mode>=6){
                for(auto& a:chart.corners)for(auto& z:a)std::cin>>z;
                for(int k=2;k<rank;++k)std::cin>>chart.prep[k].l>>chart.prep[k].h;
                sl=subset_slack(chart,rank,D);
            }
            std::cout<<priceN(fs,rank,u,prof,K,mode,&chart,&sl)<<'\n';
        }
        return 0;
    }
    int mode=std::atoi(argv[1]);
    int n,m,c,np,ng,K;I hlo,hhi;
    std::cin>>n>>m>>c>>np>>ng>>hlo>>hhi>>K;
    assert(D%np==0&&n>=8&&c>=2&&m>0&&3<=K&&K<=8);
    std::vector<B> ax(np+1),xx(n),vp(n);
    for(auto& z:ax)std::cin>>z.l>>z.h;
    for(auto& z:xx)std::cin>>z.l>>z.h;
    for(auto& z:vp)std::cin>>z.l>>z.h;
    std::vector<Profile> profiles(ng);
    for(auto& g:profiles){
        std::cin>>g.lo>>g.hi>>g.high;
        if(mode==8||mode==11)std::cin>>g.l2>>g.h2>>g.wl>>g.wh>>g.two>>g.half;
    }
    std::vector<std::vector<I>> vals(c,std::vector<I>(ng)),low(c,std::vector<I>(ng));
    std::vector<B> mass(c);
    std::vector<I> cells(c);
    int rank=std::atoi(argv[2]);
    assert(3<=rank&&rank<=6);
    int mm=argc>3?std::atoi(argv[3]):m;
    std::vector<I> baseline(c,hlo);
    if(argc>4){for(auto& z:baseline)std::cin>>z;}
    for(int v=0;v<n;++v)for(int x=0;x<n;++x){
        B s{frac(x,3*n+v+1).l,frac(x+1,3*n+v).h};
        auto norm_pair=[&](int x,int v){
            I den=I(n)*(3*n+v);
            return std::array<B,2>{frac(den-I(x)*(n-v),2*den),frac(den-I(x)*(n+v),2*den)};
        };
        auto a=norm_pair(x+1,v),b=norm_pair(x,v+1);
        auto lo=norm_pair(x+1,v),hi=norm_pair(x,v+1);
        B pq{dmul(lo[0].l,lo[1].l,false),dmul(hi[0].h,hi[1].h,true)};
        B B1{a[0].l,b[0].h},C1{norm_pair(x+1,v+1)[1].l,norm_pair(x,v)[1].h};
        B wd{qmul(xx[x].l,vp[v].l,false),qmul(xx[x].h,vp[v].h,true)};
        wd={fl(W(wd.l)*D,W(2)*n*pq.h),ce(W(wd.h)*D,W(2)*n*pq.l)};
        std::array<B,6> f={B1,C1};
        ChartTail chart;
        for(int t=0;t<4;++t){
            int xx=x+(t&1),vv=v+(t>>1);
            auto pr=norm_pair(xx,vv);
            chart.corners[t]={pr[0].h,pr[1].h,frac(xx,3*n+vv).h};
        }
        auto dfs=[&](auto&& self,int k,B u,const std::array<B,6>& f,B w)->void {
            B amin{frac(f[0].l,D+f[0].l).l,frac(f[0].h,D+f[0].h).h};
            for(int row=0;row<(k+1==rank?c:1);++row){
                int den=k+1==rank?2*c:2;
                B maxa=frac(row+1,den),mina=frac(row,den);
                B min0{std::max(amin.l,mina.l),std::max(amin.h,mina.h)};
                if(min0.l>=maxa.h)continue;
                min0.h=std::min(min0.h,maxa.h);
                B wid{std::max<I>(0,maxa.l-min0.h),maxa.h-min0.l};
                int ny=k+1==rank?m:mm;
                bool align=argc>5&&rank==3&&k==2;
                std::vector<I> cuts;
                if(align){cuts=outer_breaks(chart,mina,maxa,ny);ny=cuts.size()-1;}
                for(int y=0;y<ny;++y){
                    B a,wid1=wid;int nn=ny;
                    if(align){
                        B ll{std::max(min0.l,cuts[y]),std::max(min0.h,cuts[y])};
                        B hh{std::min(maxa.l,cuts[y+1]),std::min(maxa.h,cuts[y+1])};
                        if(ll.l>=hh.h)continue;
                        a={ll.l,hh.h};
                        wid1={std::max<I>(0,hh.l-ll.h),hh.h-ll.l};nn=1;
                    }else a={fl(W(ny-y)*min0.l+W(y)*maxa.l,ny),ce(W(ny-y-1)*min0.h+W(y+1)*maxa.h,ny)};
                    std::array<B,6> fs;fs[0]=a;
                    for(int j=0;j<k;++j)fs[j+1]=times(complement(a),f[j]);
                    B uu=times(complement(a),u),ww=add_head(a,w,ax,np,wid1,nn);
                    chart.prep[k]=a;
                    if(k+1<rank){self(self,k+1,uu,fs,ww);continue;}
                    mass[row].l+=ww.l;mass[row].h+=ww.h;++cells[row];
                    Coeff sl;
                    if(mode>=6)sl=subset_slack(chart,rank,D);
                    for(int j=0;j<ng;++j){
                        I p=mode==9?point_surrogate(fs,rank,uu,profiles[j],K,true):priceN(fs,rank,uu,profiles[j],K,mode,&chart,&sl);
                        I ex=p-baseline[row];
                        if(ex>=0)vals[row][j]+=qmul(ex,ww.h,true);
                        else vals[row][j]-=qmul(-ex,ww.l,false);
                        if(mode==9){
                            I l=point_surrogate(fs,rank,uu,profiles[j],K,false)-baseline[row];
                            if(l>=0)low[row][j]+=qmul(l,ww.l,false);
                            else low[row][j]-=qmul(-l,ww.h,true);
                        }
                    }
                }
            }
        };
        dfs(dfs,2,s,f,wd);
    }
    for(int row=0;row<c;++row){
        std::cerr<<"row "<<row<<" rank3 mass "<<mass[row].l<<":"<<mass[row].h<<" cells "<<cells[row]<<"\n";
        for(auto z:vals[row])std::cout<<z<<" ";std::cout<<"\n";
        if(mode==9){for(auto z:low[row])std::cout<<z<<" ";std::cout<<"\n";}
    }
}
