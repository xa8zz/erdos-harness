#include "board.hpp"

#include <chrono>
#include <iostream>
#include <limits>
#include <string>
#include <utility>

#ifdef PRIME_ONLY_S
#ifndef NO_PRIME_DOMINANCE
#define NO_PRIME_DOMINANCE
#endif
#ifndef NO_TWIN_MOVES
#define NO_TWIN_MOVES
#endif
#ifndef NO_UNIT_BANK_PRUNE
#define NO_UNIT_BANK_PRUNE
#endif
#endif

constexpr auto Now = std::chrono::steady_clock::now;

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
    std::vector<std::pair<int,U>> slots;
    Mask region;
};

struct Limit {};

class Solver {
    const Geometry& g;
    int sz;
    std::array<Mask,Size> down{}, up{}, strict_down{}, strict_up{};
    std::array<int,Size> num{}, bias{};
    std::array<int,Size> score_s{};
    std::vector<Group> groups;
    std::vector<int> root_options;
    std::vector<Entry> tt;
    Mask board, primes, core_atoms;
    U limit;

    Mask canonical(Mask& m) const {
        Mask choices=m;
        for (const auto& [slots,region] : groups) {
            if (slots.size()==1) continue;
            std::array<U,Size> alive;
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
#ifdef PRIME_ONLY_S
            if (c.count()!=1) continue;
#endif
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
            int w=c.count();
            m.remove(c);
            work.remove(c);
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

    int priority(int i, bool s) const {
        if (i<0) return 128;
        return s ? score_s[i] : 128*down[i].count()+bias[i];
    }

    bool after_p_open(int i, int k) {
        Mask live=board, atoms=primes;
        int r=g.isolates, score=1;
        if (i<0) --r;
        else {
            live.remove(down[i]);
            atoms.remove(down[i]);
            score=down[i].count();
        }
        int a=atoms.pop();
        if (a>=0) live.remove(up[a]);
        else if (r) --r;
        return root_query(live,r,false,k-score);
    }

    Entry& slot(Mask m, Mask bank) {
        U h=0x6319fbad6123127bULL;
        for (auto x : m.w) h=mix(x+h);
        for (auto x : bank.w) h=mix(x+h);
        return tt[h&(tt.size()-1)];
    }

#ifdef AUDIT_PRIME_DOMINANCE
    void audit_shadow(Mask m, int a, int b) const {
        Mask source=m&up[b], image;
        source.remove(up[a]);
        for (int i; (i=source.pop())>=0;) {
            auto shadow=std::int64_t(num[i]/num[b])*num[a];
            auto it=std::find(num.begin(),num.begin()+sz,shadow);
            assert(it!=num.begin()+sz && m.test(it-num.begin()));
            image.set(it-num.begin());
        }
        for (Mask todo=image; todo;) {
            Mask missing=(down[todo.pop()]&m)&up[a];
            missing.remove(up[b]);
            missing.remove(image);
            assert(!missing);
        }
    }
#endif

    struct Move { int index, gain, priority; };

    bool query(Mask m, Mask bank, bool s, int k) {
        if (nodes==limit) throw Limit{};
        ++nodes;
        if (k<=0) return true;
        k-=strip(m,bank);
        if (!m) return draft(bank,s)>=k;
        if (k<=0) return true;
        const int b_s=draft(bank,true), b_p=draft(bank,false), w=m.count();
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
        int prefer=-1;
#ifndef NO_PRIME_DOMINANCE
        if (s) {
            Mask surviving=m&core_atoms;
            prefer=surviving.pop();
            if (prefer<0) {
                int best=0;
                Mask exterior=choices&primes;
                for (int i; (i=exterior.pop())>=0;) {
                    int mass=(up[i]&m).count();
                    if (mass>best) { best=mass; prefer=i; }
                }
            }
        }
#endif
        constexpr int PV=1<<24;
#ifdef NO_UNIT_BANK_PRUNE
        const bool bank_choice=j>=0;
#else
        const bool bank_choice=j>0;
#endif
        if (bank_choice) moves[len++]={-1,j+1,(j+1)*128+(pv==-1?PV:0)};
        const auto& strict=s?strict_up:strict_down;
#ifdef PRIME_ONLY_S
        const bool require_atom=s && bool(m&primes);
#endif
#ifndef NO_TWIN_MOVES
        std::array<int,128> twins;
        twins.fill(-1);
#endif
        for (int i; (i=choices.pop())>=0;) {
            if ((s ? strict_down[i] : strict_up[i])&m) continue;
#ifdef PRIME_ONLY_S
            if (require_atom && !primes.test(i)) continue;
#endif
            if (prefer>=0 && i!=prefer && primes.test(i)) {
#ifdef AUDIT_PRIME_DOMINANCE
                audit_shadow(m,prefer,i);
#endif
                continue;
            }
            const Mask edge=strict[i]&m;
#ifndef NO_TWIN_MOVES
            U hash=0;
            for (U word : edge.w) hash=std::rotl(hash,13)^word;
            int& seen=twins[mix(hash)&(twins.size()-1)];
            if (seen>=0 && (strict[seen]&m)==edge) continue;
            seen=i;
#endif
            const int gain=1+edge.count();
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
#ifndef PRIME_ONLY_S
        hit.low[0]=std::max(hit.low[0],hit.low[1]);
        hit.high[1]=std::min(hit.high[1],hit.high[0]);
#endif
        if (witness!=-2) hit.pv[s]=witness;
        assert(hit.low[0]<=hit.high[0] && hit.low[1]<=hit.high[1]);
        return answer;
    }

public:
    U nodes=0;
    Solver(const Geometry& g, int lg, U limit)
        : g(g), sz(g.active), tt(std::size_t(1)<<lg), limit(limit) {
        if (sz>Size) throw std::invalid_argument("board exceeds mask size");
        int cur=0;
        for (int x : g.core) {
            if (std::binary_search(g.core_atoms.begin(),g.core_atoms.end(),x)) {
                core_atoms.set(cur); primes.set(cur);
            }
            num[cur++]=x;
        }
        groups.push_back({});
        for (const auto& [_,f] : g.fibers) {
            int width=int(f.size());
            primes.set(cur);
            if (width<=64) {
                U low=width==64?~U(0):(U(1)<<width)-1;
                groups.back().slots.emplace_back(cur,low);
                groups.back().region.insert(cur,low);
            }
            for (int x : f) num[cur++]=x;
        }
        assert(cur==sz);
        for (int i=0; i<sz; ++i) {
            board.set(i);
            for (int j=0; j<sz; ++j) {
                if (num[i]%num[j]==0) down[i].set(j);
                if (num[j]%num[i]==0) up[i].set(j);
            }
            strict_up[i]=up[i]; strict_up[i].clear(i);
            strict_down[i]=down[i]; strict_down[i].clear(i);
        }
        for (int i=0; i<sz; ++i) {
            score_s[i]=up[i].count();
            for (Mask a=strict_down[i]; a;) {
                int j=a.pop();
                bias[i]+=score_s[j];
            }
        }
        Mask ordered=board, choices=canonical(ordered);
        assert(ordered==board);
        for (int i; (i=choices.pop())>=0;) if (!strict_up[i]) root_options.push_back(i);
#ifdef NO_UNIT_BANK_PRUNE
        if (g.isolates) root_options.push_back(-1);
#else
        if (g.isolates && root_options.empty()) root_options.push_back(-1);
#endif
        std::sort(root_options.begin(),root_options.end(),[&](int a,int b) {
            return priority(a,false)>priority(b,false);
        });
    }

    bool root_query(Mask m, int isolates, bool s, int k) {
        Mask bank;
        if (isolates%2) bank.set(0);
        return query(m,bank,s,k-isolates/2);
    }

    int solve(bool s, int guess) {
        Mask live=board;
        int isolates=g.isolates;
        [[maybe_unused]] const bool root_p=!s;
#ifndef NO_PRIME_DOMINANCE
        if (s && g.least) {
            auto it=std::find(num.begin(),num.begin()+sz,g.least);
            if (it!=num.begin()+sz) live.remove(up[it-num.begin()]);
            else --isolates;
            s=false;
        }
#endif
        int lo=isolates/2, hi=isolates-lo+live.count();
        if (lo==hi) return lo;
        int k=std::clamp(guess,lo+1,hi);
        auto ask=[&](int t) {
#ifndef NO_PRIME_DOMINANCE
            if (root_p) {
                for (int i : root_options) if (after_p_open(i,t)) return true;
                return false;
            }
#endif
            return root_query(live,isolates,s,t);
        };
        if (ask(k)) {
            lo=k;
            for (int i=0; i<3 && lo<hi; ++i) {
                if (!ask(lo+1)) return lo;
                ++lo;
            }
        } else {
            hi=k-1;
            for (int i=0; i<3 && lo<hi; ++i) {
                if (ask(hi)) return hi;
                --hi;
            }
        }
        while (lo<hi) {
            k=(lo+hi+1)/2;
            if (ask(k)) lo=k; else hi=k-1;
        }
        return lo;
    }

    bool optimal_after(int i, bool s, int opt) {
#ifndef NO_PRIME_DOMINANCE
        if (!s) return after_p_open(i,opt);
#endif
        if (i<0)
            return root_query(board,g.isolates-1,!s,opt+(s?1:-1))!=s;
        Mask child=board;
        child.remove(s?up[i]:down[i]);
        return root_query(child,g.isolates,!s,opt+(s?1:-down[i].count()))!=s;
    }

    std::pair<int,int> opening(bool s, int opt) {
        int baseline=s?g.least:g.primorial;
        if (!baseline) return {0,-1};
#ifndef NO_PRIME_DOMINANCE
        if (s) return {baseline,1};
#endif
        int i=int(std::find(num.begin(),num.begin()+sz,baseline)-num.begin());
        if (optimal_after(i<sz?i:-1,s,opt)) return {baseline,1};
        std::vector<int> candidates;
        for (int a=0; a<sz; ++a)
            if (a!=i && !(s?strict_down[a]:strict_up[a])) candidates.push_back(a);
        std::sort(candidates.begin(),candidates.end(),[&](int a,int b) {
            return priority(a,s)>priority(b,s);
        });
        for (int a : candidates) if (optimal_after(a,s,opt)) return {num[a],0};
        if (i<sz && g.isolates && optimal_after(-1,s,opt)) return {g.first_isolate,0};
        throw std::logic_error("no optimal opening");
    }

    void grant(U more) {
        limit=more>std::numeric_limits<U>::max()-nodes ? std::numeric_limits<U>::max() : nodes+more;
    }
};

int main(int argc, char** argv) {
    if (argc>3) return 2;
    const int lg=argc>1?std::stoi(argv[1]):19;
    const U limit=argc>2?std::stoull(argv[2]):std::numeric_limits<U>::max();
    if (lg<0 || lg>26) return 2;
    std::cout<<"n,B,vertices,interacting,isolates,core,core_primes,fibers,max_fiber,"
               "faces2,faces3,faces4plus,pairs3_share_face,max_rank,"
               "E_P,E_S,opener_P,opener_S,primorial_optimal,least_optimal,nodes,seconds,status\n";
    int prev_n=0, prev_b=0, prev_isolates=0, prev_p=-1, prev_s=-1;
    for (int n,b; std::cin>>n>>b;) {
        auto start=Now();
        Geometry g(n,b);
        int p=-1,s=-1;
        U nodes=0;
        std::string status="exact";
        std::pair<int,int> po{0,-1},so{0,-1};
        if (g.active<=Size) {
            Solver engine(g,lg,limit);
            try {
                bool carry=prev_b==b && n>=prev_n && n-prev_n<=std::max(10,n/20);
                const int delta=(g.isolates-prev_isolates)/2;
                const int percent=b<=1?44:b==2?39:b==3?37:b==5?36:b==7?33:31;
                p=engine.solve(false, carry && prev_p>=0 ? prev_p+delta : g.isolates/2+g.active*percent/100);
                po=engine.opening(false,p);
            } catch (Limit&) {}
            engine.grant(limit);
            try {
                bool carry=prev_b==b && n>=prev_n && n-prev_n<=std::max(10,n/20);
                const int delta=(g.isolates-prev_isolates)/2;
                s=engine.solve(true, carry && prev_s>=0 ? prev_s+delta : g.isolates/2+g.active*27/100);
                so=engine.opening(true,s);
            } catch (Limit&) {}
            if (p<0 || s<0) status="node_limit";
            else if (g.least && (!po.first || !so.first)) status="witness_limit";
            nodes=engine.nodes;
        } else status="mask_limit";
        prev_n=n; prev_b=b; prev_isolates=g.isolates; prev_p=p; prev_s=s;
        std::cout<<n<<','<<b<<','<<g.active+g.isolates<<','<<g.active<<','<<g.isolates
                 <<','<<g.core.size()<<','<<g.core_primes<<','<<g.fibers.size()<<','<<g.max_fiber
                 <<','<<g.faces2<<','<<g.faces3<<','<<g.faces4p<<','<<g.pairs3<<','<<g.max_rank;
        for (int value : {p,s,po.first?po.first:-1,so.first?so.first:-1,po.second,so.second}) {
            std::cout<<',';
            if (value>=0) std::cout<<value;
        }
        std::cout<<','<<nodes<<','<<std::chrono::duration<double>(Now()-start).count()<<','<<status<<std::endl;
    }
}
