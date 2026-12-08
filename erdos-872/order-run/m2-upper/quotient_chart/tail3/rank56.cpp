#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using I=int64_t;
using W=__int128;
constexpr I Q=10000000000000000LL,D=1LL<<30;
I fl(W a,W b){assert(a>=0&&b>0);return I(a/b);}
I ce(W a,W b){assert(a>=0&&b>0);return I((a+b-1)/b);}
I rnd(W a,W b,bool u){return u?ce(a,b):fl(a,b);}
I qmul(I a,I b,bool u){return rnd(W(a)*b,Q,u);}
I dmul(I a,I b,bool u){return rnd(W(a)*b,D,u);}
struct B {I l,h;};
struct Corner {B value,lead;};
struct Extremes {Corner lo,hi; B bounds() const {return {lo.value.l,hi.value.h};}};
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
I price_box(const I* lo,const I* hi,int n,I slack) {
    I R=D,s=0,k=0,small=D,next=D;
    for(int j=0;j<n;++j){
        if(lo[j]>slack)R-=lo[j];
        else {s+=hi[j];++k;if(lo[j]<=small){next=small;small=lo[j];}else next=std::min(next,lo[j]);}
    }
    if(!k)return Q;
    if(!small)return 0;
    if(k==1||small+next>slack)return Q/(1+slack/small);
    R=std::min(R,slack+s);
    I v=Q;
    for(int j=0;j<n;++j)if(lo[j]<=slack)v=fl(W(v)*k*lo[j],R);
    return v;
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
    const I* residual=nullptr;
    I ph[9]={};
    W gain=0;
    int bonus_degree=0;
    I bonus_mass=0,bonus_ratio=Q;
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
    void mixed(int at,int n,int h,bool child,int unknown) {
        for(int j=at;j<N;++j){
            int nh=h+(j<heads);
            if(nh==heads)continue;
            int k=n+1;g[n]=a[j];
            bool nc=child||(j>=unknown);
            if(nc)v=ce(W(v)*Q,Q+g_smooth(g,k,false));
            if(k<K)mixed(j+1,k,nh,nc,unknown);
        }
    }
    void known(int at,int n,I total,I hi,I outside,I selected,I slack){
        for(int j=at;j<heads;++j){
            if(!a[j]||n+1==heads)continue;
            int k=n+1;I t=total+a[j],b=hi-upper[j];g[n]=a[j];g[MaxF/2+n]=upper[j];
            I s=selected+upper[j],sh=std::min(slack-a[j],outside+b);
            if(residual)sh=std::min(sh,residual[j]+ph[j+1]-s);
            I x=price_box(g,g+MaxF/2,k,sh);
            v=ce(W(v)*Q,Q+x);
            if(k+1<=bonus_degree){
                static constexpr I pp[]={0,1,4,27,256,3125,46656,823543,16777216};
                I cap=D,free=0;
                for(int i=0;i<k;++i){if(g[i]>sh)cap-=g[i];else ++free;}
                if(free<k&&cap>0){
                    W lo=W(Q)*pp[free+1]*D/cap,hi=W(Q)*pp[k+1];
                    for(int i=0;i<k;++i){
                        hi=(hi*g[MaxF/2+i]+D-1)>>30;
                        if(g[i]<=sh)lo=lo*g[i]/cap;
                    }
                    if(lo>hi){
                        gain+=lo-hi;
                        W l=lo*bonus_mass/D,h=(hi*bonus_mass+D-1)/D;
                        if(l>h)bonus_ratio=ce(W(bonus_ratio)*(Q+h),Q+l);
                    }
                }
            }
            known(j+1,k,t,b,outside,s,sh);
        }
    }
    void child_ratio(int at,int n,int h,I total,I hi,I outside,I selected,I slack,bool direct=false){
        for(int j=at;j<N;++j){
            int nh=h+(j<heads);if(nh==heads||!a[j])continue;
            int k=n+1;I t=total+a[j];g[n]=a[j];g[MaxF/2+n]=upper[j];
            if(j>=heads){
                I x=price_box(g,g+MaxF/2,k,std::min(slack-a[j],outside+hi)),y=!direct&&k<=K?g_smooth(g+MaxF/2,k,true):0;
                if(x>y)v=ce(W(v)*(Q+y),Q+x);
            }else{
                I s=selected+upper[j],sh=slack-a[j];
                if(residual)sh=std::min(sh,residual[j]+ph[j+1]-s);
                child_ratio(j+1,k,nh,t,hi-upper[j],outside,s,sh,direct);
            }
        }
    }
};
// Every child's largest normalized atom lies in [lo,hi]. Prime class
// has lo>=1/2; for high-rank composite class second atom <=(1-lo)/2.
struct Profile {I lo,hi;bool high;};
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
Shape packed_heads(const std::array<B,8>& f,int heads,I childlo,I childhi){
    Shape a;
    I A=D-childlo,high=0,prev=0;
    I lastHi=f[heads-1].h+childhi-childlo;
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

struct RootPrice{I v;W gain;I bonus_ratio;};
RootPrice root_price(const std::array<B,8>& f,int heads,B u,const I* res,int K){
    Shape a,b;
    for(int j=0;j<heads;++j){a.f[j]=f[j].l;b.f[j]=f[j].h;}
    Eval only{heads-1,heads,heads,a.f,b.f};
    only.residual=res;
    only.bonus_degree=K;
    only.bonus_mass=u.l;
    for(int j=0;j<heads;++j)only.ph[j+1]=only.ph[j]+b.f[j];
    only.known(0,0,0,only.ph[heads],u.h,0,D);
    return {only.v,only.gain,only.bonus_ratio};
}

I root_discount(RootPrice p,I unobserved){
    I ell=std::min<W>(W(4)*Q,p.gain*unobserved/(2*D)),ex=Q,term=Q;
    for(int k=1;k<=7;++k){term=fl(W(term)*ell,W(Q)*k);ex+=term;}
    return ce(W(p.v)*Q,ex);
}

I priceN(const std::array<B,8>& f,int heads,B u,Profile prof,int K,int mode,const I* res=nullptr,RootPrice root={0,0,Q}){
    Shape a=packed_heads(f,heads,u.l,u.h),b;
    auto p=packed_child(prof,u);
    for(int j=0;j<p.packed.n;++j)a.add(p.packed.f[j]);
    Eval sm{K,heads,a.n,a.f,nullptr};
    if(mode==3)sm.mixed(0,0,0,false,heads);
    else sm.rec(0,0,0,0);
    a.n=b.n=heads+1;
    for(int j=0;j<heads;++j){a.f[j]=f[j].l;b.f[j]=f[j].h;}
    a.f[heads]=p.known.l;b.f[heads]=p.known.h;
    if(mode==1)return sm.v;
    if(mode==3){
        if(!root.v)root=root_price(f,heads,u,res,K);
        Eval cr{K,heads,heads+1,a.f,b.f};
        cr.residual=res;
        for(int j=0;j<heads;++j)cr.ph[j+1]=cr.ph[j]+b.f[j];
        I outside=dmul(u.h,D-prof.lo,true);
        I tail=dmul(u.l,D-prof.hi,false);
        I rootv=p.known.l?root_discount(root,tail):qmul(root.v,root.bonus_ratio,true);
        cr.v=qmul(rootv,sm.v,true);cr.child_ratio(0,0,0,0,cr.ph[heads],outside,0,D);
        if(prof.lo<D/2||!p.known.l)return cr.v;
        Shape a2=packed_heads(f,heads,p.known.l+tail,u.h);
        a2.add(p.known.l);
        I cap=prof.high?ce(tail,2):tail;
        for(I z=tail;z>0;z-=cap)a2.add(std::min(z,cap));
        Eval sm2{K,heads,a2.n,a2.f,nullptr};
        sm2.mixed(0,0,0,false,heads+1);
        Eval ck=cr;ck.v=qmul(rootv,sm2.v,true);
        ck.child_ratio(0,0,0,0,ck.ph[heads],outside,0,D,true);
        return std::min(cr.v,ck.v);
    }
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

int main(int argc,char**argv){
    assert(argc>=2);
    if(std::string(argv[1])=="--probe"||std::string(argv[1])=="--probe-prefix"){
        bool prefix=std::string(argv[1])=="--probe-prefix";
        int rank,K,mode;
        while(std::cin>>rank>>K>>mode){
            B u;Profile prof;std::array<B,8> fs;
            for(int i=0;i<rank;++i)std::cin>>fs[i].l>>fs[i].h;
            std::cin>>u.l>>u.h>>prof.lo>>prof.hi>>prof.high;
            std::array<I,8> res{};
            if(prefix)for(int i=0;i<rank;++i)std::cin>>res[i];
            std::cout<<priceN(fs,rank,u,prof,K,mode,prefix?res.data():nullptr)<<'\n';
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
    for(auto& g:profiles)std::cin>>g.lo>>g.hi>>g.high;
    std::vector<B> mass(c);
    std::vector<I> cells(c);
    int rank=std::atoi(argv[2]);
    assert(5<=rank&&rank<=7);
    int mm=argc>3?std::atoi(argv[3]):m;
    int nm=argc>5?std::atoi(argv[5]):mm;
    int pm=argc>6?std::atoi(argv[6]):mm;
    int qm=argc>7?std::atoi(argv[7]):mm;
    int nb=1;
    if(argc>4)std::cin>>nb;
    assert(1<=nb&&nb<=16);
    std::vector<std::vector<I>> baseline(c,std::vector<I>(nb,hlo));
    if(argc>4){for(auto& row:baseline)for(auto& z:row)std::cin>>z;}
    std::vector<std::vector<I>> vals(c,std::vector<I>(ng*nb));
    auto save=[&](int row,const std::array<B,8>& f,B u,B w,const I* res){
        mass[row].l+=w.l;mass[row].h+=w.h;++cells[row];
        RootPrice rootv=(mode==3||mode==4)?root_price(f,rank,u,res,K):RootPrice{0,0,Q};
        for(int j=0;j<ng;++j){
            I p=priceN(f,rank,u,profiles[j],K,mode==4?3:mode,res,rootv);
            for(int b=0;b<nb;++b){
                I ex=p-baseline[row][b];
                if(ex>=0)vals[row][j*nb+b]+=qmul(ex,w.h,true);
                else vals[row][j*nb+b]-=qmul(-ex,w.l,false);
            }
        }
    };
    if(mode==4){
        std::vector<B> xp(np+1);
        for(auto& z:xp)std::cin>>z.l>>z.h;
        auto pr=[](I x,I v,bool first){
            B q=frac(x,3*D+v);
            B d=times(q,{first?D-v:D+v,first?D-v:D+v});
            return B{D/2-ce(d.h,2),D/2-fl(d.l,2)};
        };
        auto tcut=[](I a,I v,bool up){
            if(a>=D/2)return I(0);
            if(v>=D)return D;
            return std::min(D,rnd(W(D-2*a)*(3*D+v),D-v,up));
        };
        auto lerp=[](B a,B b,int p,int den){
            return B{fl(W(den-p)*a.l+W(p)*b.l,den),ce(W(den-p)*a.h+W(p)*b.h,den)};
        };
        for(int row=0;row<c;++row){
            std::array<B,8> f{};
            std::array<I,8> ru{};
            std::array<int,5> steps={m,mm,nm,pm,qm};
            auto forward=[&](auto&& self,int k,B L,B R,B w)->void{
                B cap=k?B{std::min(D/2,frac(L.l,D-L.l).l),std::min(D/2,frac(L.h,D-L.h).h)}:frac(row+1,2*c);
                if(k+2==rank){
                    if(3*cap.h<D)return;
                    for(int j=0;j<n;++j){
                        B v{frac(j,n).l,frac(j+1,n).h},ta{tcut(cap.h,v.l,false),tcut(cap.l,v.h,true)};
                        if(ta.l>=D)continue;
                        for(int i=0;i<n;++i){
                            B x{lerp(ta,{D,D},i,n).l,lerp(ta,{D,D},i+1,n).h};
                            B moment;
                            if(!ta.h)moment=xx[i];
                            else{
                                I lo=fl(W(xp[x.l*np/D].l)*(D-ta.h),W(D)*n);
                                I hi=ce(W(xp[ce(W(x.h)*np,D)].h)*(D-ta.l),W(D)*n);
                                moment={lo,hi};
                            }
                            B bclo=times(pr(x.h,v.l,true),pr(x.h,v.l,false));
                            B bchi=times(pr(x.l,v.h,true),pr(x.l,v.h,false));
                            B b{pr(x.h,v.l,true).l,pr(x.l,v.h,true).h};
                            B d{pr(x.h,v.h,false).l,pr(x.l,v.l,false).h};
                            B u=times(R,{frac(x.l,3*D+v.h).l,frac(x.h,3*D+v.l).h});
                            f[k]=times(R,b);f[k+1]=times(R,d);
                            ru[k]=dmul(R.h,D-b.l,true);ru[k+1]=u.h;
                            I lo=qmul(qmul(w.l,moment.l,false),vp[j].l,false);
                            I hi=qmul(qmul(w.h,moment.h,true),vp[j].h,true);
                            B ww{fl(W(lo)*D,W(2)*n*bchi.h),ce(W(hi)*D,W(2)*n*bclo.l)};
                            if(ww.h)save(row,f,u,ww,ru.data());
                        }
                    }
                    return;
                }
                B min=frac(1,rank-k+1);
                if(!k){
                    B rlo=frac(row,2*c);
                    min={std::max(min.l,rlo.l),std::max(min.h,rlo.h)};
                }
                if(min.l>=cap.h)return;
                cap={std::max(min.l,cap.l),std::max(min.h,cap.h)};
                B wid{std::max<I>(0,cap.l-min.h),cap.h-min.l};
                int nn=steps[k];
                for(int j=0;j<nn;++j){
                    B a{lerp(min,cap,j,nn).l,lerp(min,cap,j+1,nn).h};
                    f[k]=times(R,a);
                    B rr=times(R,complement(a));
                    ru[k]=rr.h;
                    B ww=add_head(a,w,ax,np,wid,nn);
                    if(ww.h)self(self,k+1,a,rr,ww);
                }
            };
            forward(forward,0,{0,0},{D,D},{Q,Q});
        }
    }else for(int v=0;v<n;++v)for(int x=0;x<n;++x){
        B slo=frac(x,3*n+v+1),shi=frac(x+1,3*n+v);
        auto norm_pair=[&](int x,int v){
            I den=I(n)*(3*n+v);
            return std::array<B,2>{frac(den-I(x)*(n-v),2*den),frac(den-I(x)*(n+v),2*den)};
        };
        auto lo=norm_pair(x+1,v),hi=norm_pair(x,v+1);
        auto ll=norm_pair(x+1,v+1),hh=norm_pair(x,v);
        B pq{dmul(lo[0].l,lo[1].l,false),dmul(hi[0].h,hi[1].h,true)};
        B wd{qmul(xx[x].l,vp[v].l,false),qmul(xx[x].h,vp[v].h,true)};
        wd={fl(W(wd.l)*D,W(2)*n*pq.h),ce(W(wd.h)*D,W(2)*n*pq.l)};
        std::array<Extremes,8> f={Extremes{{lo[0],lo[0]},{hi[0],hi[0]}},Extremes{{ll[1],ll[0]},{hh[1],hh[0]}}};
        Extremes u{{slo,hi[0]},{shi,lo[0]}};
        std::array<I,8> residual={D-lo[0].l,shi.h};
        auto dfs=[&](auto&& self,int k,Extremes u,const std::array<Extremes,8>& f,B w,const std::array<I,8>& residual)->void {
            assert(2<=k&&k<rank&&k<7);
            B low=f[0].bounds();
            B amin{frac(low.l,D+low.l).l,frac(low.h,D+low.h).h};
            for(int row=0;row<(k+1==rank?c:1);++row){
                int den=k+1==rank?2*c:2;
                B maxa=frac(row+1,den),mina=frac(row,den);
                B floor=frac(1,k+2);
                mina={std::max(mina.l,floor.l),std::max(mina.h,floor.h)};
                B min0{std::max(amin.l,mina.l),std::max(amin.h,mina.h)};
                if(min0.l>=maxa.h)continue;
                min0={std::min(min0.l,maxa.l),std::min(min0.h,maxa.h)};
                B wid{std::max<I>(0,maxa.l-min0.h),maxa.h-min0.l};
                int ny=k+1==rank?m:(k==2?nm:k==3?mm:k==4?pm:qm);
                auto next=[&](B L,int y){
                    B amin{frac(L.l,D+L.l).l,frac(L.h,D+L.h).h};
                    amin={std::min(maxa.l,std::max(amin.l,mina.l)),std::min(maxa.h,std::max(amin.h,mina.h))};
                    return B{fl(W(ny-y)*amin.l+W(y)*maxa.l,ny),ce(W(ny-y)*amin.h+W(y)*maxa.h,ny)};
                };
                for(int y=0;y<ny;++y){
                    B a0=next(f[0].lo.lead,y),a1=next(f[0].hi.lead,y+1);
                    B a{a0.l,a1.h};
                    std::array<Extremes,8> fs;fs[0]={{a0,a0},{a1,a1}};
                    auto scaled=[&](Extremes f){
                        B lo=next(f.lo.lead,y+1),hi=next(f.hi.lead,y);
                        return Extremes{{times(complement(lo),f.lo.value),lo},{times(complement(hi),f.hi.value),hi}};
                    };
                    for(int j=0;j<k;++j)fs[j+1]=scaled(f[j]);
                    Extremes uu=scaled(u);
                    B ww=add_head(a,w,ax,np,wid,ny);
                    std::array<I,8> ru;
                    ru[0]=D-a.l;
                    for(int j=0;j<k;++j)ru[j+1]=dmul(ru[0],residual[j],true);
                    ru[k]=std::min(ru[k],uu.bounds().h);
                    if(k+1<rank){self(self,k+1,uu,fs,ww,ru);continue;}
                    std::array<B,8> bounds;
                    for(int j=0;j<=k;++j)bounds[j]=fs[j].bounds();
                    save(row,bounds,uu.bounds(),ww,ru.data());
                }
            }
        };
        dfs(dfs,2,u,f,wd,residual);
    }
    for(int row=0;row<c;++row){
        std::cerr<<"row "<<row<<" mass "<<mass[row].l<<":"<<mass[row].h<<" cells "<<cells[row]<<"\n";
        for(auto z:vals[row])std::cout<<z<<" ";std::cout<<"\n";
    }
}
