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
struct H{int r=0,g=0,t=0;U u=Q,m=0;std::array<U,4>a{Q,Q,Q,Q};};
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
        return free?up(W(z)*budget,W(k)*CS):z/CS;
    }
    U solve(int j,U bud,bool free){
        if(j==n)return free?bud:1;
        U a=x[j];if(!a)return free?UINT64_MAX:MAX;
        if(j+1==n){
            if(!free)return bud/a;
            U k=std::max(U(1),bud/(2*a));
            return std::max(k*(bud-k*a),(k+1)*a<=bud?(k+1)*(bud-(k+1)*a):U(0));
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
