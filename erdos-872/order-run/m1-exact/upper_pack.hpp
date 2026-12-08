#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>

using U=std::uint64_t;
using W=unsigned __int128;
constexpr U Q=1000000000ULL,S=1000000000000ULL,MS=10000000000000000ULL,MAX=100000000ULL;
U up(W a,W b){return U((a+b-1)/b);}
U cp(U w,U b){return b>=MAX?w:up(W(w)*b,b+1);}
struct H{int r=0,g=0,t=0;U u=Q,m=0,v=0;std::array<U,4>a{Q,Q,Q,Q},b{};std::array<U,5>slack{};};
void add(H&h,int r,U u,const std::array<U,4>&a){h.r=r;h.u=std::min(h.u,u);for(int j=0;j<r;j++)h.a[j]=std::min(h.a[j],a[j]);}

struct Opt{
    std::array<U,12>x{};int n=0;
    U continuous(int j,U budget,bool free){
        while(j<n&&x[j]*(n-j+free)>budget){assert(budget>=x[j]);budget-=x[j++];}
        if(j==n)return free?budget:1;
        constexpr U CS=1000000000ULL;int k=n-j+free;U z=CS;
        for(;j<n;j++){
            if(!x[j])return free?UINT64_MAX:MAX;
            W rr=W(z)*budget,den=U(k)*x[j];
            if(rr>=W(MAX)*CS*den)return free?UINT64_MAX:MAX;
            z=up(rr,den);
        }
        if(!free)return z/CS;
        W num=W(z)*budget,den=W(k)*CS;
        return num>=den*UINT64_MAX?UINT64_MAX:up(num,den);
    }
    U solve(int j,U bud,bool free){
        if(j==n)return free?bud:1;
        U a=x[j];if(!a)return free?UINT64_MAX:MAX;
        if(j+1==n){
            if(!free)return bud/a;
            U k=std::max(U(1),bud/(2*a));
            W v=std::max(W(k)*(bud-k*a),(k+1)*a<=bud?W(k+1)*(bud-(k+1)*a):W(0));
            return std::min(v,W(UINT64_MAX));
        }
        U tail=0;for(int z=j+1;z<n;z++)tail+=x[z];assert(tail+a<=bud);
        U lim=(bud-tail)/a;
        if((n-j<=3&&lim<=24)||(n-j==2&&lim<=128)||(n-j==4&&lim<=5)){
            U mx=0;
            for(U k=1;k<=lim;k++){U v=solve(j+1,bud-k*a,free);
                if(v==UINT64_MAX||W(k)*v>=UINT64_MAX)return free?UINT64_MAX:MAX;
                mx=std::max(mx,k*v);}
            return free?mx:std::min(MAX,mx);
        }
        return continuous(j,bud,free);
    }
    void insert(const H&h,int mask,U scale){for(int j=0;j<h.r;j++)if((mask>>j)&1){
        assert(n<int(x.size()));x[n++]=U(W(scale)*h.a[j]/Q);}}
    void order(){for(int j=1;j<n;j++)for(int k=j;k>0&&x[k]>x[k-1];k--)std::swap(x[k],x[k-1]);}
    U get(bool free){if(n&&x[n-1]==0)return free?UINT64_MAX:MAX;return solve(0,Q,free);}
};

U normalized(const H&h,int mask,const Opt&input,bool free){
    int off=mask==1?0:2,n=mask==1?2:3;U best=0,need=0;Opt x=input;
    for(int j=0;j<x.n;j++)need+=x.x[j];
    for(int k=1;k<=n;k++){
        U budget=h.slack[off+k-1];
        if(!budget||budget<need)continue;
        if(budget>=10000000ULL*Q||(x.n&&!x.x[x.n-1]))return free?UINT64_MAX:MAX;
        U v=x.solve(0,budget,free);W b=W(k)*v;
        if(b>=UINT64_MAX)return free?UINT64_MAX:MAX;
        best=std::max(best,U(b));
    }
    assert(best);return best;
}

struct Unseen{
    int n=0;std::array<U,8>x{};
    Unseen(const H&h,U scale,bool active){
        if(!active)return;
        U rem=h.r<=2?h.u:Q/2,ah=Q-rem;
        U max=std::min(ah,up(Q-h.a[0],2));
        if(!max||up(rem,max)>x.size())return;
        while(rem){U z=std::min(rem,max);x[n++]=U(W(scale)*z/Q);rem-=z;}
    }
    U extra(U w,U cap,const Opt&j,U remaining,bool paid=false)const{
        U one=!paid&&cap<UINT64_MAX&&remaining?up(W(w)*cap,W(cap)+remaining):w;
        if(n<2)return one;
        U split=w;
        if(!paid&&cap<UINT64_MAX)for(int t=0;t<n;t++)split=up(W(split)*cap,W(cap)+x[t]);
        w=std::min(one,split);
        for(int k=2;k<=std::min(n,4);k++){
            U B=Q;int t=0,d=j.n+k;
            while(t<j.n&&U(d)*j.x[t]>B){B-=j.x[t++];--d;}
            U base=S;
            for(;t<j.n;t++)base=U(W(base)*d*j.x[t]/B);
            for(int mask=1;mask<(1<<n);mask++)if(__builtin_popcount(unsigned(mask))==k){
                U p=base;for(int z=0;z<n;z++)if((mask>>z)&1)p=U(W(p)*d*x[z]/B);
                assert(p<=S);w=up(W(w)*S,S+p);
            }
        }
        return w;
    }
};

U complete_high_neighbor(const H&h,const H&y,bool normalized_dimer=false){
    U w=S,z=U(W(h.u)*y.u/Q);Unseen un(y,h.u,y.r==1);
    for(int a=0;a<(1<<h.r)-1;a++){
        U inv=0,c0=0,n0=UINT64_MAX,single=S;
        for(int b=0;b<(1<<y.r);b++){
            Opt opt;opt.insert(h,a,Q);opt.insert(y,b,h.u);opt.order();
            bool tight=normalized_dimer&&h.r==2&&a;
            Opt rel;if(tight){rel.insert(y,b,Q);rel.order();}
            if(b){
                U bb=opt.get(false);if(tight)bb=std::min(bb,normalized(h,a,rel,false));
                if(!(b&(b-1))){single=cp(single,bb);if(bb<MAX)inv+=up(S,bb);}else w=cp(w,bb);
            }
            U c=opt.get(true),ncap=tight?normalized(h,a,rel,true):UINT64_MAX;
            if(!b){
                c0=c;n0=ncap;U next=single,ib=0;
                if(c<UINT64_MAX&&z){next=up(W(single)*c,W(c)+z);ib=up(W(S)*z,c);}
                if(ncap<UINT64_MAX&&y.u){next=std::min(next,up(W(single)*ncap,W(ncap)+y.u));ib=std::max(ib,up(W(S)*y.u,ncap));}
                single=next;inv+=ib;
                w=un.extra(w,c,opt,z,true);
            }else{
                U next=un.extra(w,c,opt,z);
                if(ncap<UINT64_MAX&&y.u)next=std::min(next,up(W(w)*ncap,W(ncap)+y.u));
                w=next;
            }
        }
        U v=c0<UINT64_MAX?U(W(S)*h.u/c0):0;if(n0<UINT64_MAX)v=std::max(v,U(W(S)*Q/n0));
        if(v>inv)single=up(W(single)*S*S,W(S)*S+W(v-inv)*single);
        w=up(W(w)*single,S);
    }
    return w;
}
