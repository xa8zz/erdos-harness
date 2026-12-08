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
#include <string_view>
#include <vector>

using u64 = std::uint64_t;
using half = unsigned __int128;
#ifdef A3_WIDE
constexpr int SIZE=256;
struct U {
    half low,high;
    constexpr U(half low=0,half high=0):low(low),high(high){}
    explicit operator bool() const {return low||high;}
    explicit operator int() const {return int(low);}
    explicit operator u64() const {return u64(low);}
    friend bool operator==(U,U)=default;
    friend U operator<<(U x,int s){
        if(s>=128) return {0,x.low<<(s-128)};
        if(!s) return x;
        return {x.low<<s,(x.high<<s)|(x.low>>(128-s))};
    }
    friend U operator>>(U x,int s){
        if(s>=128) return {x.high>>(s-128),0};
        if(!s) return x;
        return {(x.low>>s)|(x.high<<(128-s)),x.high>>s};
    }
    friend U operator&(U a,U b){return {a.low&b.low,a.high&b.high};}
    friend U operator|(U a,U b){return {a.low|b.low,a.high|b.high};}
    friend U operator~(U a){return {~a.low,~a.high};}
    friend U operator-(U a,unsigned b){return {a.low-b,a.high-(a.low<b)};}
    U& operator&=(U b){return *this=*this&b;}
    U& operator|=(U b){return *this=*this|b;}
};
static int first_half(half x){return u64(x)? std::countr_zero(u64(x)) : 64+std::countr_zero(u64(x>>64));}
static int count_half(half x){return std::popcount(u64(x))+std::popcount(u64(x>>64));}
static int first(U x) {return x.low ? first_half(x.low) : 128+first_half(x.high);}
static int count(U x) {return count_half(x.low)+count_half(x.high);}
#else
using U=half;
constexpr int SIZE=128;
static int first(U x) { return u64(x) ? std::countr_zero(u64(x)) : 64+std::countr_zero(u64(x>>64)); }
static int count(U x) { return std::popcount(u64(x)) + std::popcount(u64(x>>64)); }
#endif
static U bit(int x) { return U(1) << x; }
static U ones(int x) { return x == SIZE ? ~U(0) : bit(x)-1; }
static u64 mix(u64 x) {
    x ^= x>>30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x>>27; x *= 0x94d049bb133111ebULL;
    return x ^ (x>>31);
}

struct Entry {
    u64 lo, hi;
#ifdef A3_WIDE
    u64 xlo,xhi;
#endif
    std::uint8_t flags;
    std::uint16_t lower, upper;
};

struct Solver {
    int n, sz, core_end;
    std::array<U,SIZE> nb{}, chain{};
    std::array<int,SIZE> value{}, order_p{}, order_s{}, order_pack{};
    std::vector<std::pair<int,int>> fibers;
    std::vector<Entry> tt;
    u64 nodes = 0;

    Solver(int n, int lg) : n(n), sz(n-1), tt(size_t(1)<<lg) {
        if(n<2 || n>1+SIZE) throw std::invalid_argument("board exceeds bitset");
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
        std::array<int,SIZE> burn{};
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

    U representatives(U m) const {
        U out=m&ones(core_end);
        int previous=-1;
        for(auto [start,width]:fibers){
            int a=int((m>>start)&ones(width));
            if(!a)break;
            if(a!=previous)out|=U(a)<<start;
            previous=a;
        }
        return out;
    }

    int pure_draft(U m,int pass,bool s) const {
        int base=pass,h=0,spread[SIZE/2+1];
        U rem=m;
        while(rem){
            int i=first(rem);
            U nei=nb[i]&m&~bit(i);
            if(!nei)return -1;
            U comp=(nb[first(nei)]|nb[i])&m;
            int low=SIZE,high=0;
            for(U undone=comp;undone;){
                int j=first(undone);
                U adj=nb[j]&m&~bit(j);
                if(adj&~comp)return -1;
                U part=comp&~adj;
                if(part&~undone)return -1;
                for(U c=part&~bit(j);c;c&=c-1){
                    int a=first(c);
                    if((nb[a]&m&~bit(a))!=adj)return -1;
                }
                int d=count(part);
                high=std::max(high,d);low=std::min(low,d);
                undone&=~part;
            }
            base+=low;spread[h++]=high-low;
            rem&=~comp;
        }
        std::sort(spread,spread+h,std::greater<>());
        for(int j=s;j<h;j+=2)base+=spread[j];
        return base;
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
        const u64 lo=u64(m), hi=u64(m>>64);
        const int flags=1+int(s)*2+pass;
        u64 h=mix(lo ^ mix(hi+u64(flags)*0x9e3779b97f4a7c15ULL));
#ifdef A3_WIDE
        const u64 xlo=u64(m>>128), xhi=u64(m>>192);
        h=mix(h^mix(xlo)^mix(xhi+1));
#endif
        Entry& item=tt[h&(tt.size()-1)];
        auto matches=[&](){
            return item.flags==flags && item.lo==lo && item.hi==hi
#ifdef A3_WIDE
                && item.xlo==xlo && item.xhi==xhi
#endif
                ;
        };
        bool hit=matches();
        int lb=hit ? item.lower : 1+pass;
        int ub=hit ? item.upper : count(m)+pass;
        if(k<=lb) return true;
        if(k>ub) return false;
        if(!hit){
            int draft=pure_draft(m,pass,s);
            if(draft>=0) lb=ub=draft;
            else{
                U used=0,left=m;
                int packing=0,cover=0;
                for(int z=0;z<sz;++z){
                    int i=order_pack[z]; if(!(m&bit(i)))continue;
                    U c=m&nb[i];
                    if(!(c&used)){++packing;used|=c;}
                    if(left&bit(i)){++cover;left&=~chain[i];}
                }
                lb=pass+packing;ub=pass+cover;
            }
        }
        bool answer;
        if(k<=lb) answer=true;
        else if(k>ub) answer=false;
        else {
            const auto& ord=s ? order_s : order_p;
            answer=s;
            U available=representatives(m);
            for(int z=0;z<sz;z++){
                int i=ord[z]; if(!(available&bit(i))) continue;
                bool child=at_least(m&~nb[i],pass,!s,k-1);
                if(child!=s){answer=child;break;}
            }
            if(answer==s && pass) answer=at_least(m,0,!s,k-1);
        }
        if(answer) lb=std::max(lb,k); else ub=std::min(ub,k-1);
        if(matches()){
            lb=std::max<int>(lb,item.lower); ub=std::min<int>(ub,item.upper);
        }
        item={lo,hi,
#ifdef A3_WIDE
              xlo,xhi,
#endif
              std::uint8_t(flags),std::uint16_t(lb),std::uint16_t(ub)};
        return answer;
    }

    int solve(U board,int last,bool s,int guess) {
        int lo=1,hi=(last+1)/2;
        guess=std::clamp(guess,lo,hi);
        if(at_least(board,0,s,guess)){
            lo=guess;
            for(int j=1;j<=3 && lo<hi;++j){
                if(!at_least(board,0,s,lo+1))return lo;
                ++lo;
            }
        }else{
            hi=guess-1;
            for(int j=0;j<3 && lo<hi;++j){
                if(at_least(board,0,s,hi))return hi;
                --hi;
            }
        }
        while(lo<hi){
            int mid=(lo+hi+1)/2;
            if(at_least(board,0,s,mid)) lo=mid; else hi=mid-1;
        }
        return lo;
    }

    int position(U m,bool s) {
        int lo=0,hi=count(m);
        while(lo<hi){
            int k=(lo+hi+1)/2;
            if(at_least(m,0,s,k))lo=k;else hi=k-1;
        }
        return lo;
    }

    void openings(bool s,int opt) {
        std::vector<int> best;
        int best_upper=s?sz:0;
        for(int i=0;i<sz;++i){
            U child=ones(sz)&~nb[i];
            bool optimal=s ? !at_least(child,0,false,opt) : at_least(child,0,true,opt-1);
            if(optimal)best.push_back(value[i]);
            if(value[i]*2<=n)continue;
            if(optimal){best_upper=opt;continue;}
            if(best_upper==opt)continue;
            if(s){
                int t=opt+1;
                while(t<best_upper && at_least(child,0,false,t))++t;
                best_upper=std::min(best_upper,t);
            }else{
                int t=opt-1;
                while(t>best_upper && !at_least(child,0,true,t-1))--t;
                best_upper=std::max(best_upper,t);
            }
        }
        std::sort(best.begin(),best.end());
        std::cout<<n<<","<<(s?"S":"P")<<","<<opt<<","<<best_upper<<",";
        for(size_t i=0;i<best.size();++i)std::cout<<(i?" ":"")<<best[i];
        std::cout<<std::endl;
    }
};

int main(int argc,char** argv){
    if(argc>=4 && std::string_view(argv[1])=="range"){
        int start=std::atoi(argv[2]),end=std::atoi(argv[3]);
        if(start<2 || start>end)return 2;
        Solver g(end,argc>4?std::atoi(argv[4]):21);
        int p=std::lround(.35*start),s=std::lround(.285*start);
        std::cout<<"n,L_P,L_S,nodes,seconds\n";
        for(int n=start;n<=end;++n){
            auto t=std::chrono::steady_clock::now();g.nodes=0;
            U board=0;for(int i=0;i<g.sz;++i)if(g.value[i]<=n)board|=bit(i);
            p=g.solve(board,n,false,p);s=g.solve(board,n,true,s);
            double dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
            std::cout<<n<<","<<p<<","<<s<<","<<g.nodes<<","<<dt<<std::endl;
        }
        return 0;
    }
    if(argc>=3 && std::string_view(argv[1])=="position"){
        Solver g(std::atoi(argv[2]),19);
        U m=ones(g.sz);
        for(int a=3;a<argc;++a){
            int x=std::atoi(argv[a]);
            auto it=std::find(g.value.begin(),g.value.begin()+g.sz,x);
            if(it==g.value.begin()+g.sz || !(m&bit(it-g.value.begin()))){
                std::cerr<<"illegal move "<<x<<"\n";return 2;
            }
            m&=~g.nb[it-g.value.begin()];
        }
        std::cout<<"live_count,remaining_P,remaining_S\n"<<count(m)<<","<<g.position(m,false)<<","<<g.position(m,true)<<"\n";
        return 0;
    }
    if(argc<3 || argc>6){ std::cerr<<"exact FIRST LAST [TT_LOG2=21] [STEP=1] [open]\n"; return 2; }
    int step=argc>4?std::atoi(argv[4]):1;
    if(step<=0) return 2;
    bool open=argc==6 && std::string_view(argv[5])=="open";
    std::cout<<(open?"n,first,unrestricted,best_upper_half_opening,all_optimal_openings\n":"n,L_P,L_S,nodes,seconds\n");
    int prev_p=0,prev_s=0;
    for(int n=std::atoi(argv[1]);n<=std::atoi(argv[2]);n+=step){
        auto start=std::chrono::steady_clock::now();
        Solver g(n,argc>3?std::atoi(argv[3]):21);
        int guess_p=prev_p?prev_p:std::lround(.35*n),guess_s=prev_s?prev_s:std::lround(.285*n);
        int p=g.solve(ones(g.sz),n,false,guess_p),s=g.solve(ones(g.sz),n,true,guess_s);
        prev_p=p;prev_s=s;
        double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        if(open){g.openings(false,p);g.openings(true,s);}
        else std::cout<<n<<","<<p<<","<<s<<","<<g.nodes<<","<<seconds<<std::endl;
    }
    return 0;
}
