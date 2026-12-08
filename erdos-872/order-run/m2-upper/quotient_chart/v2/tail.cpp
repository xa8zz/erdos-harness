#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=int64_t;
using W=__int128;
constexpr I Q=1000000000000LL;
I ce(W a,W b){assert(a>=0&&b>0);return I((a+b-1)/b);}
I offer_known(const I* x,int n,I total,I D) {
    I R=D,k=0,small=D,next=D;
    for(int j=0;j<n;++j){
        if(x[j]>D-total)R-=x[j];
        else {++k;if(x[j]<=small){next=small;small=x[j];}else next=std::min(next,x[j]);}
    }
    if(!k)return Q;
    if(k==1)return Q/(R/small);
    if(small+next>D-total)return Q/(1+(D-total)/small);
    I g=Q;
    for(int j=0;j<n;++j)if(x[j]<=D-total)g=I(W(g)*k*x[j]/R);
    return g;
}
struct Shape {
    I f[24];int known,N;
    void add(I a){assert(a>=0&&N<24);if(a)f[N++]=a;}
    I surv(int K,I D,int locked_deg=0) const {
        I S[24],v=Q;
        auto rec=[&](auto&& self,int at,int n,I t,int actual,I tt)->void{
            for(int j=at;j<N;++j){
                int k=n+1,na=actual+(j<known);I t0=t+f[j],t1=tt+(j<known?f[j]:0);
                S[n]=f[j];I g=Q;
                if(na==k)g=offer_known(S,k,t0,D);
                else {
                    I R=D;int d=k;
                    if(k<=locked_deg)for(int l=0;l<na;++l)if(S[l]>D-t1){R-=S[l];--d;}
                    if(d==k)for(int l=0;l<k;++l)g=I(W(g)*d*S[l]/D);
                    else for(int l=0;l<k;++l)if(l>=na||S[l]<=D-t1)g=I(W(g)*d*S[l]/R);
                }
                v=ce(W(v)*Q,Q+g);
                if(k<K)self(self,j+1,k,t0,na,t1);
            }
        };
        rec(rec,0,0,0,0,0);return v;
    }
};
void pack(Shape& f,I total,I cap,int q,I D){
    cap=std::max(cap,ce(D,12));
    I prev=0;
    for(int k=1;prev<total;++k){
        I cum=std::min(total,prev+cap);
        if(k<q)cum=std::min(cum,(total+prev+1)/2);
        f.add(cum-prev);prev=cum;
    }
}
I prefix_price(const Shape& a,I D,int K,int r,I rest_hi,int mode,bool exact_rank){
    I v=a.surv(K,D,mode?K:0);
    if(mode<2||!exact_rank||K<r-1)return v;
    I g=Q,d=r-a.known;
    for(int i=0;i<a.known;++i)g=ce(W(g)*r*(a.f[i]+2),D);
    for(int i=0;i<d;++i)g=ce(W(g)*r*rest_hi,D*d);
    g=std::min(g,Q);
    I w=a.surv(r,D,K);
    return std::min(v,ce(W(w)*(Q+g),Q));
}
struct Bucket{
    std::vector<I> base,mass,cap2,cap3,cap4;
};
int main(int argc,char**argv){
    int mode=argc>1?std::atoi(argv[1]):0;
    int m,t,cm,hg,fg,nb,max_degree;
    std::cin>>m>>t>>cm>>hg>>fg>>nb>>max_degree;
    assert(m%(2*t)==0&&m%hg==0&&hg%(2*t)==0&&hg%fg==0&&fg%(2*t)==0);
    std::vector<I> pt(m+1);
    for(auto& x:pt)std::cin>>x;
    std::vector<Bucket> bs(nb);
    for(auto& g:bs){
        g.base.resize(t);g.mass.resize(t);g.cap2.resize(cm/2+1);g.cap3.resize(cm/2+1);g.cap4.resize(cm+1);
        for(auto&x:g.base)std::cin>>x;
        for(auto&x:g.mass)std::cin>>x;
        for(auto&x:g.cap2)std::cin>>x;
        for(auto&x:g.cap3)std::cin>>x;
        for(auto&x:g.cap4)std::cin>>x;
    }
    std::vector<I> sum(t);
    for(int g=0;g<nb;++g){
        int r=5+g,K=std::min(max_degree,r-1);
        auto& [base,mass,cap2,cap3,cap4]=bs[g];
        std::vector<I> prefix(hg*hg),p2f(fg*fg),p3f(fg*fg*fg);
        for(int i=0;i<hg/2;++i)for(int j=0;j<hg;++j)prefix[i*hg+j]=base[i*2*t/hg];
        for(int i=0;i<fg/2;++i)for(int j=0;j<fg;++j){
            p2f[i*fg+j]=base[i*2*t/fg];
            for(int k=0;k<fg;++k)p3f[(i*fg+j)*fg+k]=base[i*2*t/fg];
        }
        std::vector<I> save2(t),save3(t),save4(t),gross(t);
        for(int i=0;i<t;++i)gross[i]=ce(W(base[i])*mass[i],Q);
        for(I i=1;i<m/2;++i)for(I j=1;j+1<=i && i+2*j+3<=m;++j) {
            I rh=m-i-j,rl=rh-2,cdf=cap2[std::min<I>(cm/2,cm*j/rh)];
            if(!cdf||!rl)continue;
            Shape a{{2*i,2*j},2,2};pack(a,2*rl,2*(j+1),r-2,2*m);
            I v=prefix_price(a,2*m,K,r,2*rh,mode,g+1<nb),start=base[i*2*t/m];
            if(v>=start)continue;
            I& h=prefix[(i*hg/m)*hg+j*hg/m],&l=p2f[(i*fg/m)*fg+j*fg/m];
            h=std::min(h,v);l=std::min(l,v);
            I ex=I(W(start-v-1)*cdf/Q);
            save2[i*2*t/m]+=I(W(ex)*pt[rh]/(W(Q)*(i+1)*(j+1)));
        }
        for(I i=1;i<hg/2;++i)for(I j=1;j+1<=i&&i+2*j+3<=hg;++j)
            for(I k=1;k+1<=j&&i+j+2*k+4<=hg;++k){
                I rh=hg-i-j-k,rl=rh-3,cdf=cap3[std::min<I>(cm/2,cm*k/rh)];
                if(!cdf||!rl)continue;
                I h=prefix[i*hg+j];
                Shape a{{2*i,2*j,2*k},3,3};pack(a,2*rl,2*(k+1),r-3,2*hg);
                I v=std::min(h,prefix_price(a,2*hg,K,r,2*rh,mode,g+1<nb));
                I& l=p3f[((i*fg/hg)*fg+j*fg/hg)*fg+k*fg/hg];
                l=std::min(l,v);
                I ex=I(W(std::max<I>(0,h-v-1))*cdf/Q);
                save3[i*2*t/hg]+=I(W(ex)*pt[rh*(m/hg)]/(W(Q)*(i+1)*(j+1)*(k+1)));
            }
        for(I i=1;i<fg/2;++i)for(I j=1;j+1<=i&&i+2*j+3<=fg;++j)
            for(I k=1;k+1<=j&&i+j+2*k+4<=fg;++k)
                for(I l=1;l+1<=k&&i+j+k+2*l+5<=fg;++l){
                    I rh=fg-i-j-k-l,rl=rh-4,cdf=cap4[std::min<I>(cm,cm*l/rh)];
                    if(!cdf||!rl)continue;
                    I h=std::min(p2f[i*fg+j],p3f[(i*fg+j)*fg+k]);
                    Shape a{{2*i,2*j,2*k,2*l},4,4};pack(a,2*rl,2*(l+1),r-4,2*fg);
                    I v=std::min(h,prefix_price(a,2*fg,K,r,2*rh,mode,g+1<nb));
                    I ex=I(W(std::max<I>(0,h-v-1))*cdf/Q);
                    save4[i*2*t/fg]+=I(W(ex)*pt[rh*(m/fg)]/(W(Q)*(i+1)*(j+1)*(k+1)*(l+1)));
                }
        I a=0,b=0,c=0,d=0;
        for(int i=0;i<t;++i){I net=gross[i]-save2[i]-save3[i]-save4[i];assert(net>=0);sum[i]+=net;a+=gross[i];b+=save2[i];c+=save3[i];d+=save4[i];}
        std::cerr<<"rank "<<r<<": "<<a<<" <global, prefixes> "<<b<<" "<<c<<" "<<d<<"\n";
        std::cerr<<"bucket "<<r<<' ';for(int i=0;i<t;++i)std::cerr<<gross[i]-save2[i]-save3[i]-save4[i]<<' ';std::cerr<<'\n';
    }
    for(I x:sum)std::cout<<x<<' ';std::cout<<'\n';
}
