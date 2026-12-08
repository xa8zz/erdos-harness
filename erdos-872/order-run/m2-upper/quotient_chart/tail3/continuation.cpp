#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using I=int64_t;
using W=__int128_t;
constexpr I Q=1000000000000LL,D=1LL<<30,P=1LL<<58;
constexpr int F=24;

I flo(W a,W b){assert(a>=0&&b>0);return I(a/b);}
I cei(W a,W b){return flo(a+b-1,b);}
struct B {I l,h;};
B frac(I a,I b){return {flo(W(a)*D,b),cei(W(a)*D,b)};}
B times(B a,B b){return {flo(W(a.l)*b.l,D),cei(W(a.h)*b.h,D)};}
B comp(B v){return {D-v.h,D-v.l};}
I offer(const I* a,const I* h,int k,I slack){
    I R=D,small=D,next=D,n=0,s=0;
    assert(slack>=0);
    for(int j=0;j<k;++j){
        if(a[j]>slack)R-=a[j];
        else {s+=h[j];++n;if(a[j]<=small){next=small;small=a[j];}else next=std::min(next,a[j]);}
    }
    if(!n)return Q;
    if(small+next>slack)return Q/(1+slack/small);
    I p=Q;
    R=std::min(R,slack+s);
    for(int j=0;j<k;++j)if(a[j]<=slack)p=flo(W(p)*n*a[j],R);
    return p;
}

struct Bucket {
    int r,K,cm;
    std::vector<I> base,mass;
    struct Cap {int threshold;std::vector<I> lo,hi;};
    std::vector<Cap> cdf;
};

I price(const std::array<B,F>& f,int n,B x,B residual,int rank,int K,I nextcap=D/2) {
    std::array<I,F> shape;
    I prev=0,sumhi=0,A=D-residual.l;
    I lastHi=f[n-1].h+residual.h-residual.l;
    for(int k=1;k<=n;++k){
        I without=sumhi+f[k-1].h,with=sumhi+lastHi;
        I low1=0,low2=0;
        for(int j=k;j<n;++j)low1+=f[j].l;
        for(int j=k-1;j<n-1;++j)low2+=f[j].l;
        I s=k==n?A:std::max(prev,std::max(std::min(without,A-low1),std::min(with,A-low2)));
        assert(s<=A);
        shape[k-1]=s-prev;
        assert(s>=prev);
        prev=s;sumhi=without;
    }
    I ca=std::min(nextcap,std::min(D/2,frac(x.h,D-x.h).h));
    I cap=cei(W(residual.l)*std::max(ca,cei(D,12)),D),N=n;
    for(int k=n+1;prev<D;++k){
        assert(N<F);
        I s=std::min(D,prev+cap);
        if(k<rank)s=std::min(s,(D+prev+1)/2);
        shape[N++]=s-prev;prev=s;
    }
    static constexpr I pp[]={0,1,4,27,256,3125,46656,823543,16777216,387420489,10000000000LL};
    I v=Q;
    std::array<I,11> all{},sum{},all2{},sum2{},all3{},sum3{},unk{};
    all[0]=all2[0]=all3[0]=unk[0]=P;
    for(int j=0;j<N;++j){
        I x=shape[j],y=(W(x)*x+3)>>2,z=W(x)*x*x>>32;
        for(int k=std::min(K,j+1);k>=1;--k){
            I a=W(all[k-1])*x>>30,b=(W(all2[k-1])*y+P-1)>>58;
            all[k]+=a;all2[k]+=b;
            if(j>=n){sum[k]+=a;sum2[k]+=b;unk[k]+=W(unk[k-1])*x>>30;}
            if(k<=7){
                I c=W(all3[k-1])*z>>58;
                all3[k]+=c;
                if(j>=n)sum3[k]+=c;
            }
        }
    }
    W slog_=0;
    std::array<I,11> gmax;
    if(K>=8){
        auto packed=shape;
        std::sort(packed.begin(),packed.begin()+N,std::greater<I>());
        I last=0;
        for(int j=n;j<N;++j)last=std::max(last,shape[j]);
        I prod=P;
        for(int k=1;k<=K;++k){
            W with=k<=N?((W(prod)*last+D-1)>>30):0;
            gmax[k]=std::min<W>(P,with*pp[k]);
            if(k<=N)prod=(W(prod)*packed[k-1]+D-1)>>30;
        }
    }
    for(int k=1;k<=K;++k){
        W lin=W(sum[k])*pp[k];
        W s=lin-(W(sum2[k])*pp[k]*pp[k]+1)/2;
        if(k<=7)s+=W(sum3[k])*pp[k]*pp[k]*pp[k]/6;
        if(K>=8)s=std::max(s,lin*(2*W(P)-gmax[k])/(2*W(P)));
        slog_+=std::max<W>(0,s);
    }
    I a[F],h[F];
    auto improve=[&](auto&& self,int at,int k,I t,I sum)->void{
        for(int j=at;j<n;++j){
            if(!f[j].l)continue;
            I s=t+f[j].l,b=sum-f[j].h;
            a[k-1]=f[j].l;h[k-1]=f[j].h;
            I slack=std::min(D-s,residual.h+b),R=D;
            v=cei(W(v)*Q,Q+offer(a,h,k,slack));
            int free=0;
            for(int l=0;l<k;++l){
                if(a[l]>slack)R-=a[l];
                else ++free;
            }
            if(free<k)for(int q=1;k+q<=K&&unk[q];++q){
                W hi=W(unk[q])*pp[k+q],lo=unk[q];
                for(int i=0;i<q;++i)lo=lo*D/R;
                lo*=pp[free+q];
                for(int i=0;i<k;++i){
                    hi=(hi*h[i]+D-1)>>30;
                    if(a[i]<=slack)lo=lo*a[i]/R;
                }
                if(lo>hi)slog_+=lo<P?(lo-hi)*P/(P+lo):(lo-hi)/2;
            }
            self(self,j+1,k+1,s,b);
        }
    };
    improve(improve,0,1,0,sumhi);
    I slog=std::min<W>(slog_,W(31)*P);
    I ex=P,term=P;
    for(int i=1;i<=12;++i){
        term=flo(W(term)*(slog/16),W(P)*i);
        ex+=term;
    }
    I z=cei(W(P)*P,ex);
    for(int i=0;i<4;++i)z=(W(z)*z+P-1)>>58;
    return cei(W(v)*z,P);
}

int main(int argc,char** argv){
    if(argc>1&&std::string(argv[1])=="probe"){
        int n,r,K;
        while(std::cin>>n>>r>>K){
            std::array<B,F> f;
            B a,R;
            for(int j=0;j<n;++j)std::cin>>f[j].l>>f[j].h;
            std::cin>>a.l>>a.h>>R.l>>R.h;
            std::cout<<price(f,n,a,R,r,K)<<"\n";
        }
        return 0;
    }
    bool signed_mode=argc>1&&std::string(argv[1])=="signed";
    int t,cm,nb,np,nd;
    std::cin>>t>>cm>>nb>>np>>nd;
    assert(np>0&&D%np==0&&nd>0&&nd<=8);
    std::vector<int> steps(nd);
    for(auto &x:steps)std::cin>>x;
    std::vector<I> power(np+1);
    for(auto&x:power)std::cin>>x;
    std::vector<I> reference(t);
    if(signed_mode)for(auto&x:reference)std::cin>>x;
    std::vector<I> matrix(t);
    for(int j=0;j<nb;++j){
        Bucket b;
        std::cin>>b.r>>b.K;
        assert(nd<=b.r-2&&b.K<=10&&b.K<b.r);
        b.cm=cm;b.base.resize(t);b.mass.resize(t);b.cdf.resize(nd+1);
        for(auto&x:b.base)std::cin>>x;
        for(auto&x:b.mass)std::cin>>x;
        for(auto& row:b.cdf){
            std::cin>>row.threshold;
            row.lo.resize(cm/2+1);row.hi.resize(cm/2+1);
            for(auto& x:row.lo)std::cin>>x;
            for(auto& x:row.hi)std::cin>>x;
        }
        std::vector<I> v(t);
        for(int row=0;row<t;++row){
            std::array<B,F> f;
            auto recurse=[&](auto&&self,int n,B L,B R,B priorR,B w,I start)->B{
                const int m=steps[n];
                B cap=n?B{std::min(D/2,frac(L.l,D-L.l).l),std::min(D/2,frac(L.h,D-L.h).h)}:B{D,D};
                B out{0,0};
                for(int i=0;i<m;++i){
                    I k=n?i:row*m+i,den=n?m:2*t*m;
                    if(!k&&!signed_mode)continue;
                    B y{frac(k,den).l,frac(k+1,den).h};
                    B x=times(y,cap);
                    auto& c=b.cdf[n];
                    I j0=std::min<I>(cm/2,cei(W(cap.l)*k*cm,W(D)*den));
                    I j1=std::min<I>(cm/2,flo(W(cap.l)*(k+1)*cm,W(D)*den));
                    I j2=std::min<I>(cm/2,flo(W(cap.h)*k*cm,W(D)*den));
                    I j3=std::min<I>(cm/2,cei(W(cap.h)*(k+1)*cm,W(D)*den));
                    I mhi=std::max<I>(0,c.hi[j3]-(j2>=c.threshold?c.hi[j2]:c.lo[j2])+1);
                    I mlow=0;
                    if(j1>j0){
                        I other=c.lo[j1]-(j0>=c.threshold?c.lo[j0]:c.hi[j0]);
                        if(j0<c.threshold&&c.threshold<j1)other=std::max(other,c.lo[j1]-c.lo[c.threshold]);
                        mlow=std::max<I>(0,other-1);
                    }
                    auto charge=[&](I p){
                        I a=p-reference[row];
                        return a>=0?cei(W(a)*cei(W(mhi)*w.h,Q),Q):-flo(W(-a)*flo(W(mlow)*w.l,Q),Q);
                    };
                    if(!k){
                        I p=n?std::min(start,price(f,n,L,R,b.r,b.K,x.h)):start;
                        out.h+=charge(p);
                        continue;
                    }
                    I mean=flo(W(cap.l)*2*k*(k+1),W(den)*(2*k+1));
                    I p=power[(D-mean)*np/D+!!((D-mean)*np%D)];
                    I wh=0;
                    if(signed_mode){
                        I xu=cei(W(cap.h)*k,den);
                        I pu=(power[(D-xu)*np/D]+power[(D-x.h)*np/D])/2+2;
                        I q=2*k+1,z=cei(Q,q),l=0;
                        for(int j=1;j<=9;j+=2){l+=cei(2*z,j);z=cei(z,q*q);}
                        l+=cei(W(2)*z*q*q,11*(q*q-1));
                        wh=cei(W(pu)*l,Q);
                    }
                    I q=2*k+1,z=Q/q,l=0;
                    for(int j=1;j<=9;j+=2){l+=2*z/j;z/=q*q;}
                    I coeff=flo(W(p)*l,Q),a=flo(W(w.l)*coeff,Q);
                    I capindex=std::min<I>(cm/2,cm*x.l/(D-x.l));
                    mlow=std::max(mlow,flo(W(coeff)*b.cdf[n+1].lo[capindex],Q));
                    I hiindex=std::min<I>(cm/2,cei(W(cm)*x.h,D-x.h)), mh=b.cdf[n+1].hi[hiindex];
                    if(signed_mode)mhi=std::min(mhi,cei(W(wh)*mh,Q));
                    if((!signed_mode&&!a)||!mhi)continue;
                    B Rnew=times(R,comp(x));
                    f[n]=times(R,x);
                    if(n){
                        I plo=std::min(std::min(L.l,(D-L.l)/2),std::min(L.h,(D-L.h)/2));
                        I phi=std::max(std::min(L.l,(D-L.l+1)/2),std::min(L.h,(D-L.h+1)/2));
                        if(3*L.l<=D&&3*L.h>=D)phi=cei(D,3);
                        B heads=times(y,{plo,phi});
                        auto f2=times(priorR,heads);
                        f[n]={std::max(f[n].l,f2.l),std::min(f[n].h,f2.h)};
                        I lo=D-L.h-cei(W(y.h)*std::min(L.h,(D-L.h+1)/2),D);
                        I hi=D-L.l-flo(W(y.l)*std::min(L.l,(D-L.l)/2),D);
                        B e=times(priorR,{lo,hi});
                        Rnew={std::max(Rnew.l,e.l),std::min(Rnew.h,e.h)};
                    }
                    I g=std::min(start,price(f,n+1,x,Rnew,b.r,b.K));
                    I save=flo(W(start-g)*mlow,Q);
                    out.l+=flo(W(save)*w.l,Q);
                    B child{0,0};
                    if(n+1<nd&&mh)child=self(self,n+1,x,Rnew,R,{a,cei(W(w.h)*wh,Q)},g);
                    out.l+=child.l;
                    if(signed_mode){
                        I est=charge(g)-child.l;
                        if(n+1<nd&&mh)est=std::min(est,child.h);
                        out.h+=est;
                    }
                }
                return out;
            };
            I gross=cei(W(b.base[row])*b.mass[row],Q);
            B res=recurse(recurse,0,{0,0},{D,D},{D,D},{Q,Q},b.base[row]);
            v[row]=gross-res.l;
            if(signed_mode)v[row]=std::min(v[row],cei(W(reference[row])*b.mass[row],Q)+res.h);
            assert(v[row]>=0);
            matrix[row]+=v[row];
            std::cerr<<v[row]<<" ";
        }
        std::cerr<<" rank "<<b.r<<"\n";
    }
    for(int i=0;i<t;++i)std::cout<<matrix[i]<<" ";
    std::cout<<"\n";
}
