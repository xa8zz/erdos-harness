#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

using U = unsigned __int128;
using u64 = std::uint64_t;
static U bit(int x) { return U(1) << x; }
static U ones(int x) { return x == 128 ? ~U(0) : bit(x)-1; }
static int first(U x) { return u64(x) ? std::countr_zero(u64(x)) : 64+std::countr_zero(u64(x>>64)); }
static int count(U x) { return std::popcount(u64(x)) + std::popcount(u64(x>>64)); }
static u64 mix(u64 x) {
    x ^= x>>30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x>>27; x *= 0x94d049bb133111ebULL;
    return x ^ (x>>31);
}

struct Entry {
    u64 lo, hi;
    std::uint8_t flags, lower, upper;
};

struct Solver {
    int n, sz, core_end;
    std::array<U,128> nb{}, chain{};
    std::array<int,128> value{}, order_p{}, order_s{}, order_pack{};
    std::vector<std::pair<int,int>> fibers;
    std::vector<Entry> tt;
    u64 nodes = 0;

    Solver(int n, int lg) : n(n), sz(n-1), tt(size_t(1)<<lg) {
        if(n<2 || n>129) throw std::invalid_argument("2 <= n <= 129");
        std::vector<int> spf(n+1), large;
        for(int p=2;p<=n;++p) if(!spf[p]){
            for(int x=p;x<=n;x+=p) if(!spf[x]) spf[x]=p;
            if(p*p>n) large.push_back(p);
        }
        int cursor=0;
        for(int x=2;x<=n;++x){
            int y=x; while(y>1 && spf[y]*spf[y]<=n) y/=spf[y];
            if(y==1) value[cursor++]=x;
        }
        core_end=cursor;
        for(int p:large){
            fibers.emplace_back(cursor,n/p);
            for(int j=1;j*p<=n;++j) value[cursor++]=j*p;
        }
        if(cursor!=sz) throw std::logic_error("vertex partition");
        for(int i=0;i<sz;i++) for(int j=0;j<sz;j++){
            if(value[i]%value[j]==0 || value[j]%value[i]==0) nb[i]|=bit(j);
            if((value[i]>>std::countr_zero(unsigned(value[i])))==
               (value[j]>>std::countr_zero(unsigned(value[j])))) chain[i]|=bit(j);
        }
        std::iota(order_p.begin(),order_p.end(),0);
        order_s=order_pack=order_p;
        std::array<int,128> burn{};
        for(int i=0;i<sz;i++){
            burn[i]=-count(nb[i]);
            for(U a=nb[i]&~bit(i);a;a&=a-1)
                burn[i]+=value[first(a)]<=n/2 ? 100*count(nb[first(a)]) : 0;
        }
        std::sort(order_p.begin(),order_p.begin()+sz,[&](int i,int j){
            return std::pair(burn[i],value[i])>std::pair(burn[j],value[j]);
        });
        std::sort(order_s.begin(),order_s.begin()+sz,[&](int i,int j){
            return std::pair(count(nb[i]),-value[i])>std::pair(count(nb[j]),-value[j]);
        });
        std::reverse_copy(order_s.begin(),order_s.begin()+sz,order_pack.begin());
    }

    U canonical(U m) const {
        int f[64], amt=0;
        for(auto [start,width]:fibers){
            int a=int((m>>start)&ones(width));
            if(!a) continue;
            int i=amt++;
            while(i && f[i-1]<a){ f[i]=f[i-1]; --i; }
            f[i]=a;
        }
        m &= ones(core_end);
        for(int i=0;i<amt;i++) m|=U(f[i])<<fibers[i].first;
        return m;
    }

    int strip(U& m) const {
        int moves=0;
        for(U work=m;work;){
            int i=first(work);
            U c=nb[i]&m, other=c&~bit(i);
            bool clique=true;
            for(U a=other;a;a&=a-1) if((nb[first(a)]&m)!=c){clique=false;break;}
            if(clique){work&=~c;m&=~c;++moves;}
            else work&=work-1;
        }
        return moves;
    }

    bool at_least(U m,int pass,bool s,int k) {
        ++nodes;
        pass+=strip(m);
        k-=pass&~1; pass&=1;
        if(!m) return pass>=k;
        if(k<=pass+1) return true;
        if(k>count(m)+pass) return false;
        m=canonical(m);
        const u64 lo=m, hi=m>>64;
        const int flags=1+int(s)*2+pass;
        const u64 h=mix(lo ^ mix(hi+u64(flags)*0x9e3779b97f4a7c15ULL));
        Entry& item=tt[h&(tt.size()-1)];
        bool hit=item.flags==flags && item.lo==lo && item.hi==hi;
        int lb=hit ? item.lower : 1+pass;
        int ub=hit ? item.upper : count(m)+pass;
        if(k<=lb) return true;
        if(k>ub) return false;
        if(!hit){
            U used=0, left=m;
            int packing=0, cover=0;
            for(int z=0;z<sz;++z){
                int i=order_pack[z]; if(!(m&bit(i))) continue;
                U c=m&nb[i];
                if(!(c&used)){++packing;used|=c;}
                if(left&bit(i)){++cover;left&=~chain[i];}
            }
            lb=pass+packing; ub=pass+cover;
        }
        bool answer;
        if(k<=lb) answer=true;
        else if(k>ub) answer=false;
        else {
            const auto& ord=s ? order_s : order_p;
            answer=s;
            for(int z=0;z<sz;z++){
                int i=ord[z]; if(!(m&bit(i))) continue;
                bool child=at_least(m&~nb[i],pass,!s,k-1);
                if(child!=s){answer=child;break;}
            }
            if(answer==s && pass) answer=at_least(m,0,!s,k-1);
        }
        if(answer) lb=std::max(lb,k); else ub=std::min(ub,k-1);
        if(item.flags==flags && item.lo==lo && item.hi==hi){
            lb=std::max<int>(lb,item.lower); ub=std::min<int>(ub,item.upper);
        }
        item={lo,hi,std::uint8_t(flags),std::uint8_t(lb),std::uint8_t(ub)};
        return answer;
    }

    int solve(bool s) {
        int lo=1,hi=(n+1)/2;
        while(lo<hi){
            int mid=(lo+hi+1)/2;
            if(at_least(ones(sz),0,s,mid)) lo=mid; else hi=mid-1;
        }
        return lo;
    }
};

int main(int argc,char** argv){
    if(argc<3 || argc>5){ std::cerr<<"exact FIRST LAST [TT_LOG2=21] [STEP=1]\n"; return 2; }
    int step=argc>4?std::atoi(argv[4]):1;
    if(step<=0) return 2;
    std::cout<<"n,L_P,L_S,nodes,seconds\n";
    for(int n=std::atoi(argv[1]);n<=std::atoi(argv[2]);n+=step){
        auto start=std::chrono::steady_clock::now();
        Solver g(n,argc>3?std::atoi(argv[3]):21);
        int p=g.solve(false),s=g.solve(true);
        double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        std::cout<<n<<","<<p<<","<<s<<","<<g.nodes<<","<<seconds<<std::endl;
    }
}
