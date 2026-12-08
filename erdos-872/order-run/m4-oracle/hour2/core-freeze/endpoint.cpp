#include <algorithm>
#include <bit>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <queue>
#include <span>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;

enum Color : uint8_t { LIVE, D, U };

struct Board {
    int n, tail;
    vector<int> spf, offset, divisor, primes;
    vector<uint8_t> omega;

    explicit Board(int n): n(n), tail(int(n / pow(log(double(n)), 2))),
        spf(n+1), offset(n+2), omega(n+1) {
        vector<int> count(n+1), exp(n+1);
        count[1] = 1;
        for (int x=2; x<=n; ++x) {
            if (!spf[x]) {
                spf[x] = x;
                primes.push_back(x);
            }
            const int p=spf[x], y=x/p;
            omega[x] = omega[y]+1;
            exp[x] = p==spf[y] ? exp[y]+1 : 1;
            count[x] = count[y]/exp[x]*(exp[x]+1);
            offset[x+1] = offset[x]+count[x]-2;
            for (int d: primes) {
                if (d>p || d>n/x) break;
                spf[x*d] = d;
            }
        }
        divisor.resize(offset.back());
        vector<int> ds;
        ds.reserve(512);
        for (int x=2; x<=n; ++x) {
            if (spf[x]==x) continue;
            ds.assign(1,1);
            for (int y=x; y>1;) {
                const int p=spf[y], k=int(ds.size());
                int power=1;
                do {
                    y/=p;
                    power*=p;
                    for (int j=0; j<k; ++j) ds.push_back(ds[j]*power);
                } while (spf[y]==p);
            }
            if (ds.back()!=x || int(ds.size())!=count[x]) throw logic_error("divisors");
            copy(ds.begin()+1, ds.end()-1, divisor.begin()+offset[x]);
        }
    }

    span<const int> ds(int x) const {
        return span(divisor).subspan(offset[x], offset[x+1]-offset[x]);
    }
};

struct Minima {
    vector<int> heap, index;
    const vector<int64_t>& score;
    const vector<int>& up;
    bool use_degree;

    Minima(int n, const vector<int64_t>& score, const vector<int>& up, bool use_degree)
        : index(n+1,-1), score(score), up(up), use_degree(use_degree) {}

    bool better(int a, int b) const {
        if (score[a]!=score[b]) return score[a]>score[b];
        if (use_degree && up[a]!=up[b]) return up[a]>up[b];
        return a<b;
    }

    void assign(int i, int x) { heap[i]=x; index[x]=i; }

    void fix(int x) {
        int i=index[x];
        if (i && better(x, heap[(i-1)/4])) {
            while (i && better(x, heap[(i-1)/4])) {
                assign(i,heap[(i-1)/4]);
                i=(i-1)/4;
            }
        } else {
            const int k=int(heap.size());
            while (4*i+1<k) {
                int best=4*i+1;
                for (int j=best+1; j<min(4*i+5,k); ++j)
                    if (better(heap[j],heap[best])) best=j;
                if (!better(heap[best],x)) break;
                assign(i,heap[best]);
                i=best;
            }
        }
        assign(i,x);
    }

    void add(int x) {
        index[x]=int(heap.size());
        heap.push_back(x);
        fix(x);
    }

    void erase(int x) {
        const int i=index[x], y=heap.back();
        index[x]=-1;
        heap.pop_back();
        if (x!=y) {
            assign(i,y);
            fix(y);
        }
    }
};

struct Fiber {
    uint64_t mask=0;
    int count=0, assigned_d=0, assigned_u=0, vertices=0, score=0;
};

struct Match {
    const Board& b;
    int n, Y, left, core_left, ply=0, score=0, first_p=0, first_s=0;
    int core_p_plies=0, core_s_plies=0, choice_core_s=0;
    int gate_checks=0, gate_disagreements=0, first_gate_disagreement=0;
    int freeze_ply=-1, freeze_score=0, freeze_live=0;
    uint64_t core_mask=0;
    char freeze_next='-';
    bool raw_p, raw_s, p_first, force, trace;
    vector<Color> color;
    vector<int> up, down, tail_up, weight, marked, removed, changed, min_slot, s_up;
    vector<int64_t> s_score;
    vector<pair<int,int64_t>> min_updates;
    vector<uint8_t> new_minimum;
    vector<int> potential;
    Minima minima;
    priority_queue<pair<double,int>> maxima;
    vector<Fiber> fibers;
    vector<int> untouched;

    Match(const Board& b, int Y, bool p_first, bool raw_p, bool raw_s, bool force, bool trace)
        : b(b), n(b.n), Y(Y), left(n-1), core_left(max(0,Y-1)), raw_p(raw_p), raw_s(raw_s),
          p_first(p_first), force(force), trace(trace), color(n+1,LIVE), up(n+1), down(n+1),
          tail_up(raw_p?0:n+1), weight(n+1), marked(n+1), min_slot(n+1,-1),
          s_up(raw_s?0:n+1), s_score(n+1), new_minimum(n+1), potential(raw_p?0:n/2+1),
          minima(n,s_score,s_up,!raw_s), fibers(Y+1) {
        color[0]=color[1]=U;
        for (int i=1; i<int(potential.size()); ++i)
            potential[i]=int(lround(16*log2(1.0+i)));
        for (int x=2; x<=n; ++x) {
            down[x]=int(b.ds(x).size());
            up[x]=n/x-1;
            if (!raw_p) tail_up[x]=n/x-max(1,b.tail/x);
            weight[x]=s_weight(x);
        }
        vector<pair<double,int>> initial;
        initial.reserve(n/2);
        for (int x=2; x<=n; ++x) {
            if (!up[x]) initial.emplace_back(p_score(x), x);
            if (!down[x]) add_min(x);
        }
        maxima=priority_queue<pair<double,int>>(less<pair<double,int>>(),move(initial));
    }

    double p_score(int x) const {
        if (raw_p) {
            double v=0;
            for (int d: b.ds(x)) if (color[d]==LIVE) {
                const double u=up[d];
                v+=(u*u*u)/double(uint64_t(1)<<(2*(b.omega[d]-1)));
            }
            return v/(n/x);
        }
        int v=64*(x>b.tail);
        for (int d: b.ds(x)) if (color[d]==LIVE)
            v+=64*(d>b.tail)+(potential[tail_up[d]]>>(b.omega[d]-1));
        return v;
    }

    int s_weight(int x) const {
        if (raw_s) {
            const int d=down[x]+up[x]+2;
            return (3*65536+d/2)/d;
        }
        if (x<=b.tail) return 0;
        const int d=down[x]+1;
        return (65536+d/2)/d;
    }

    int factor(int x) const { return raw_s && b.spf[x]==x ? 3 : 2; }

    void add_min(int x) {
        int64_t v=raw_s ? 0 : weight[x];
        for (int y=2*x; y<=n; y+=x) if (color[y]==LIVE) v+=weight[y];
        s_score[x]=v*factor(x);
        if (!raw_s) s_up[x]=up[x];
        new_minimum[x]=0;
        minima.add(x);
    }

    int choose_p() {
        while (!maxima.empty()) {
            auto [bound,x]=maxima.top();
            if (color[x]!=LIVE) { maxima.pop(); continue; }
            const double now=p_score(x);
            if (bound!=now) { maxima.pop(); maxima.emplace(now,x); continue; }
            return x;
        }
        throw logic_error("no maximum");
    }

    int choose_s() {
        if (minima.heap.empty()) throw logic_error("no minimum");
        const int unrestricted=minima.heap.front();
        if (core_left) {
            ++gate_checks;
            int best=0;
            for (int x=2; x<=Y; ++x)
                if (minima.index[x]>=0 && (!best || minima.better(x,best))) best=x;
            if (!best) throw logic_error("no core minimum");
            if (best!=unrestricted) {
                ++gate_disagreements;
                if (!first_gate_disagreement) first_gate_disagreement=ply+1;
            }
            if (force) return best;
        }
        return unrestricted;
    }

    void kill(int x, Color to) {
        if (color[x]!=LIVE) return;
        color[x]=to;
        --left;
        if (to==D && x>b.tail) ++score;
        if (x<=Y) --core_left;
        if (minima.index[x]>=0) minima.erase(x);
        removed.push_back(x);
    }

    void touch(int x) {
        if (marked[x]==ply) return;
        marked[x]=ply;
        changed.push_back(x);
    }

    void mark_min_score(int x, int64_t delta=0) {
        if (min_slot[x]<0) {
            min_slot[x]=int(min_updates.size());
            min_updates.emplace_back(x,delta);
        } else min_updates[min_slot[x]].second+=delta;
    }

    void weight_change(int x, int delta) {
        if (!delta) return;
        for (int d: b.ds(x)) if (minima.index[d]>=0)
            mark_min_score(d,int64_t(delta)*factor(d));
    }

    void play(bool p, int x) {
        if (color[x]!=LIVE || (p ? up[x] : down[x])) throw logic_error("illegal endpoint");
        ++ply;
        if (p) {
            if (!first_p) first_p=x;
        } else {
            if (!first_s) first_s=x;
            if (x<=Y) ++choice_core_s;
        }
        const int before=core_left;
        removed.clear();
        changed.clear();
        min_updates.clear();
        kill(x,p?D:U);
        if (p) {
            for (int d: b.ds(x)) kill(d,D);
            for (int d: removed)
                for (int y=2*d; y<=n; y+=d) if (color[y]==LIVE) {
                    --down[y];
                    touch(y);
                }
        } else {
            for (int y=2*x; y<=n; y+=x) kill(y,U);
            for (int y: removed) {
                weight_change(y,-weight[y]);
                for (int d: b.ds(y)) if (color[d]==LIVE) {
                    --up[d];
                    if (!raw_p && y>b.tail) --tail_up[d];
                    touch(d);
                }
            }
        }
        if (before>core_left) (p ? core_p_plies : core_s_plies)++;
        for (int y: changed) {
            const int next=s_weight(y);
            weight_change(y,next-weight[y]);
            weight[y]=next;
            if (p && !down[y]) new_minimum[y]=1;
            if (!p && !up[y]) maxima.emplace(p_score(y),y);
            if (!p && !raw_s && minima.index[y]>=0) mark_min_score(y);
        }
        for (auto [y,delta]: min_updates) {
            min_slot[y]=-1;
            s_score[y]+=delta;
            if (!raw_s) s_up[y]=up[y];
            minima.fix(y);
        }
        for (int y: changed) if (new_minimum[y]) add_min(y);
        if (trace) {
            sort(removed.begin(),removed.end());
            cout<<"T,"<<ply<<','<<(p?'P':'S')<<','<<x;
            for (int y: removed) cout<<','<<y;
            cout<<'\n';
        }
    }

    void snapshot(bool p) {
        freeze_ply=ply;
        freeze_next=left ? (p?'P':'S') : '-';
        freeze_score=score;
        freeze_live=left;
        for (int d=2; d<=Y; ++d) if (color[d]==D) core_mask|=uint64_t(1)<<(d-2);
        if (Y<2) return;
        auto start=upper_bound(b.primes.begin(),b.primes.end(),n/Y);
        for (int q=1; q<Y; ++q)
            fibers[q].mask=(1|(core_mask<<1))&((uint64_t(1)<<q)-1);
        for (auto it=start; it!=b.primes.end(); ++it) {
            const int p=*it, q=n/p;
            auto& f=fibers[q];
            if (color[p]==D) { ++f.assigned_d; continue; }
            if (color[p]==U) { ++f.assigned_u; continue; }
            ++f.count;
            for (int k=1; k<=q; ++k) {
                if ((color[p*k]==LIVE)!=bool(f.mask&(uint64_t(1)<<(k-1))))
                    throw logic_error("untouched fiber mask");
                if (color[p*k]==LIVE) ++f.vertices;
            }
            untouched.push_back(p);
        }
    }

    void run() {
        bool p=p_first;
        if (!core_left) snapshot(p);
        while (left) {
            play(p,p ? choose_p() : choose_s());
            p=!p;
            if (!core_left && freeze_ply<0) snapshot(p);
        }
        for (int p: untouched) {
            auto& f=fibers[n/p];
            for (int k=1; k<=n/p; ++k)
                if ((f.mask&(uint64_t(1)<<(k-1))) && p*k>b.tail && color[p*k]==D)
                    ++f.score;
        }
        int count=0, vertices=0, fiber_score=0, fibers_d=0, fibers_u=0;
        for (auto f: fibers) {
            count+=f.count;
            vertices+=f.vertices;
            fiber_score+=f.score;
            fibers_d+=f.assigned_d;
            fibers_u+=f.assigned_u;
        }
        const string id=to_string(n)+','+to_string(Y)+','+(p_first?"P":"S")+','+
            (raw_p?"raw":"tail")+','+(raw_s?"raw":"tail")+','+(force?"force":"control");
        cout<<"M,"<<id<<','<<b.tail<<','<<score<<','<<ply<<','<<first_p<<','<<first_s<<','
            <<freeze_ply<<','<<freeze_next<<','<<freeze_live<<','<<freeze_score<<','
            <<hex<<core_mask<<dec<<','<<popcount(core_mask)<<','<<max(0,Y-1)-popcount(core_mask)<<','
            <<core_p_plies<<','<<core_s_plies<<','<<choice_core_s<<','<<gate_checks<<','
            <<gate_disagreements<<','<<first_gate_disagreement<<','<<count<<','<<fibers_d<<','
            <<fibers_u<<','<<vertices<<','<<fiber_score<<','<<score-fiber_score<<','
            <<score-fiber_score-freeze_score<<'\n';
        for (int q=1; q<Y; ++q) {
            const auto& f=fibers[q];
            cout<<"F,"<<id<<','<<q<<','<<hex<<core_mask<<','<<f.mask<<dec<<','
                <<f.count<<','<<f.assigned_d<<','<<f.assigned_u<<','<<f.vertices<<','<<f.score<<'\n';
        }
    }
};

int main(int argc,char** argv) {
    if (argc<7 || argc>8) {
        cerr<<"Usage: endpoint N default|Y P|S raw|tail raw|tail control|force|both [trace]\n";
        return 1;
    }
    const int n=stoi(argv[1]);
    const int Y=string(argv[2])=="default" ? int(sqrt(double(n))/pow(log(double(n)),2)) : stoi(argv[2]);
    const string starter=argv[3], p=argv[4], s=argv[5], force=argv[6];
    if (n<2 || Y<0 || Y>63 || int64_t(Y)*Y>n || (starter!="P" && starter!="S") ||
        (p!="raw" && p!="tail") || (s!="raw" && s!="tail") ||
        (force!="force" && force!="control" && force!="both") ||
        (argc==8 && string(argv[7])!="trace")) throw invalid_argument("match");
    auto time=chrono::steady_clock::now();
    const Board board(n);
    for (bool forced: {false,true}) if (force=="both" || forced==(force=="force"))
        Match(board,Y,starter=="P",p=="raw",s=="raw",forced,argc==8).run();
    cerr<<n<<' '<<Y<<' '<<starter<<' '<<p<<' '<<s<<' '<<force<<": "
        <<chrono::duration<double>(chrono::steady_clock::now()-time).count()<<" s\n";
}
