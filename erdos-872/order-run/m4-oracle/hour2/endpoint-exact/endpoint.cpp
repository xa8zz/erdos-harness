#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using U = std::uint64_t;
#ifndef WORDS
#define WORDS 4
#endif
static_assert(1<=WORDS && WORDS<=16);
constexpr int Size = 64 * WORDS;
constexpr auto Now = std::chrono::steady_clock::now;

struct Mask {
    std::array<U, WORDS> w{};
    bool operator==(const Mask&) const = default;
    explicit operator bool() const { for (U x : w) if (x) return true; return false; }
    Mask operator&(const Mask& b) const {
        Mask r;
        for (int i=0; i<WORDS; ++i) r.w[i]=w[i]&b.w[i];
        return r;
    }
    void operator|=(const Mask& b) {
        for (int i=0; i<WORDS; ++i) w[i]|=b.w[i];
    }
    void remove(const Mask& b) {
        for (int i=0; i<WORDS; ++i) w[i]&=~b.w[i];
    }
    bool test(int i) const { return (w[i/64]>>(i%64))&1; }
    void toggle(int i) { w[i/64]^=U{1}<<(i%64); }
    void set(int i) { w[i/64]|=U{1}<<(i%64); }
    void clear(int i) { w[i/64]&=~(U{1}<<(i%64)); }
    int pop() {
        for (int i=0; i<WORDS; ++i) if (w[i]) {
            int j=std::countr_zero(w[i]);
            w[i]&=w[i]-1;
            return 64*i+j;
        }
        return -1;
    }
    int last() const {
        for (int i=WORDS-1; i>=0; --i) if (w[i])
            return 64*i+63-std::countl_zero(w[i]);
        return -1;
    }
    int count() const {
        int s=0;
        for (U x : w) s+=std::popcount(x);
        return s;
    }
    unsigned extract(int j, unsigned low) const {
        assert(0<=j && j<Size);
        U r=w[j/64]>>(j%64);
        if (j%64 && j/64+1<WORDS) r|=w[j/64+1]<<(64-j%64);
        return unsigned(r)&low;
    }
    void insert(int j, unsigned v) {
        assert(0<=j && j<Size);
        w[j/64]|=U(v)<<(j%64);
        if (j%64 && j/64+1<WORDS) w[j/64+1]|=U(v)>>(64-j%64);
    }
};

static U mix(U x) {
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}

struct Entry {
    Mask m, bank;
    std::array<std::uint16_t, 2> low{}, high{};
    std::array<int, 2> pv{-2,-2};
    bool valid=false;
};

struct Group {
    std::vector<std::pair<int,unsigned>> slots;
    Mask region;
};

struct Limit {};

class Solver {
    int sz;
    std::array<Mask,Size> down{}, up{}, strict_down{}, strict_up{};
    std::array<int,Size> num{}, bias{};
    std::array<int,Size> score_s{};
    std::vector<Group> groups;
    std::vector<Entry> tt;
    Mask board, target;
    U limit;

    int wt(Mask m) const { return (m&target).count(); }

    Mask canonical(Mask& m) const {
        Mask choices=m;
        for (const auto& [slots,region] : groups) {
            if (slots.size()==1) continue;
            std::array<unsigned,Size> alive;
            int used=0;
            for (const auto& [start,low] : slots) {
                auto a=m.extract(start,low);
                if (a) {
                    int j=used++;
                    while (j && a>alive[j-1]) { alive[j]=alive[j-1]; --j; }
                    alive[j]=a;
                }
            }
            if (!used) continue;
            m.remove(region);
            choices.remove(region);
            for (int i=0; i<used; ++i) {
                const auto [start,low]=slots[i];
                assert((alive[i]&low)==alive[i]);
                m.insert(start,alive[i]);
                if (!i || alive[i]!=alive[i-1]) choices.insert(start,alive[i]);
            }
        }
        return choices;
    }

    int strip(Mask& m, Mask& bank) const {
        int paid=0;
        Mask work=m;
        for (int i; (i=work.pop())>=0;) {
            if (strict_down[i]&m) continue;
            Mask c=up[i]&m;
            bool has_max=false, closed=true;
            for (Mask check=c; check;) {
                int j=check.pop();
                Mask d=down[j]&m;
                if (d==c) has_max=true;
                Mask external=d;
                external.remove(c);
                if (external) { closed=false; break; }
            }
            if (!closed || !has_max) continue;
            int w=wt(c);
            m.remove(c);
            work.remove(c);
            if (!w) continue;
            if (bank.test(w-1)) paid+=w;
            bank.toggle(w-1);
        }
        return paid;
    }

    static int draft(Mask b, bool s) {
        int w=0;
        for (int j; (j=b.last())>=0; s=!s) {
            if (!s) w+=j+1;
            b.clear(j);
        }
        return w;
    }

    Entry& slot(Mask m, Mask bank) {
        U h=0x6319fbad6123127bULL;
        for (auto x : m.w) h=mix(x+h);
        for (auto x : bank.w) h=mix(x+h);
        return tt[h&(tt.size()-1)];
    }

    struct Move { int index, gain, priority; };

    bool query(Mask m, Mask bank, bool s, int k) {
        if (++nodes>limit) throw Limit{};
        if (k<=0) return true;
        k-=strip(m,bank);
        if (!m) return draft(bank,s)>=k;
        if (k<=0) return true;
        const int b_s=draft(bank,true), b_p=draft(bank,false), w=wt(m);
        const int b_now=s?b_s:b_p;
        if (k<=b_now) return true;
        if (k>w+b_now) return false;
        Mask choices=canonical(m);
        Entry& hit=slot(m,bank);
        auto matches=[&] { return hit.valid && hit.m==m && hit.bank==bank; };
        bool same=matches();
        int lb=same ? hit.low[s] : b_now;
        int ub=same ? hit.high[s] : w+b_now;
        if (k<=lb) return true;
        if (k>ub) return false;
        std::array<Move,Size+1> moves;
        int len=0, j=bank.last(), pv=same ? hit.pv[s] : -2, witness=-2;
        constexpr int PV=1<<24;
        if (j>=0) moves[len++]={-1,j+1,(j+1)*128+(pv==-1?PV:0)};
        for (int i; (i=choices.pop())>=0;) {
            if ((s ? strict_down[i] : strict_up[i])&m) continue;
            const int gain=wt((s?up[i]:down[i])&m);
            moves[len++]={i,gain,gain*128+(s?score_s[i]:bias[i])+(pv==i?PV:0)};
        }
        bool answer=s;
        auto order=[](Move a, Move b) { return a.priority>b.priority; };
        std::sort(moves.begin(),moves.begin()+len,order);
        for (int a=0; a<len; ++a) {
            auto [i,gain,priority]=moves[a];
            if ((!s && (i>=0?gain+b_s:b_p)>=k)
                || (s && (i>=0?w-gain+b_p:w+b_s)<k)) {
                answer=!s; witness=i; break;
            }
            Mask child=m, b=bank;
            if (i<0) b.clear(j);
            else child.remove(s?up[i]:down[i]);
            if (query(child,b,!s,k-(s?0:gain))!=s) { answer=!s; witness=i; break; }
        }
        if (!matches()) {
            hit={m,bank,{std::uint16_t(b_p),std::uint16_t(b_s)},
                {std::uint16_t(w+b_p),std::uint16_t(w+b_s)},{-2,-2},true};
        }
        if (answer) lb=std::max(lb,k); else ub=std::min(ub,k-1);
        hit.low[s]=std::max<int>(hit.low[s],lb);
        hit.high[s]=std::min<int>(hit.high[s],ub);
        hit.low[0]=std::max(hit.low[0],hit.low[1]);
        hit.high[1]=std::min(hit.high[1],hit.high[0]);
        if (witness!=-2) hit.pv[s]=witness;
        assert(hit.low[0]<=hit.high[0] && hit.low[1]<=hit.high[1]);
        return answer;
    }

public:
    U nodes=0;
    Solver(int n, int cut, int lg, U limit) : sz(n-1), tt(std::size_t(1)<<lg), limit(limit) {
        if (n<2 || n>Size+1) throw std::invalid_argument("board exceeds mask size");
        std::vector<int> spf(n+1), primes;
        for (int p=2; p<=n; ++p) if (!spf[p]) {
            for (int x=p; x<=n; x+=p) if (!spf[x]) spf[x]=p;
            if (p*p>n) primes.push_back(p);
        }
        int cur=0;
        for (int x=2; x<=n; ++x) {
            int y=x;
            while (y>1 && spf[y]*spf[y]<=n) y/=spf[y];
            if (y==1) num[cur++]=x;
        }
        int last_flags=-1;
        for (int p : primes) {
            int width=n/p, flags=std::min(width,cut/p);
            const unsigned low=(1U<<width)-1;
            if (flags!=last_flags) groups.push_back({});
            groups.back().slots.emplace_back(cur,low);
            groups.back().region.insert(cur,low);
            last_flags=flags;
            for (int j=1; j<=width; ++j) num[cur++]=j*p;
        }
        assert(cur==sz);
        for (int i=0; i<sz; ++i) {
            board.set(i);
            if (num[i]>cut) target.set(i);
            for (int j=0; j<sz; ++j) {
                if (num[i]%num[j]==0) down[i].set(j);
                if (num[j]%num[i]==0) up[i].set(j);
            }
            strict_up[i]=up[i]; strict_up[i].clear(i);
            strict_down[i]=down[i]; strict_down[i].clear(i);
        }
        for (int i=0; i<sz; ++i) {
            score_s[i]=wt(up[i]);
            for (Mask a=strict_down[i]; a;) {
                int j=a.pop();
                bias[i]+=score_s[j];
            }
        }
    }

    int solve(bool s, int guess) {
        int lo=0, hi=wt(board), k=std::clamp(guess,1,std::max(1,hi));
        if (hi==0) return 0;
        while (lo<hi) {
            if (query(board,{},s,k)) {
                lo=k;
                if (lo==hi || !query(board,{},s,k+1)) return lo;
                ++lo;
            } else {
                hi=k-1;
                if (lo==hi || query(board,{},s,hi)) return hi;
                --hi;
            }
            k=(lo+hi+1)/2;
        }
        return lo;
    }

    int target_size() const { return wt(board); }
};

int main(int argc, char** argv) {
    if (argc>3) return 2;
    const int lg=argc>1?std::stoi(argv[1]):19;
    const U limit=argc>2?std::stoull(argv[2]):std::numeric_limits<U>::max();
    if (lg<0 || lg>26) return 2;
    std::cout<<"n,cut,target,E_P,E_S,nodes,seconds\n";
    int prev_n=0, prev_p=-1, prev_s=-1;
    for (int n,cut; std::cin>>n>>cut;) {
        auto start=Now();
        Solver engine(n,cut,lg,limit);
        int p=-1,s=-1;
        try {
            const int gap=n-prev_n, t=engine.target_size();
            p=engine.solve(false, gap>=0 && gap<10 && prev_p>=0 ? prev_p+gap*2/5 : t*2/5);
            s=engine.solve(true, gap>=0 && gap<10 && prev_s>=0 ? prev_s+gap/4 : t*9/40);
        } catch (Limit&) {}
        prev_n=n; prev_p=p; prev_s=s;
        std::cout<<n<<','<<cut<<','<<engine.target_size()<<',';
        if (p>=0) std::cout<<p;
        std::cout<<',';
        if (s>=0) std::cout<<s;
        std::cout<<','<<engine.nodes<<','<<std::chrono::duration<double>(Now()-start).count()<<std::endl;
    }
}
