#include <algorithm>
#include <array>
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

enum Color : uint8_t { OUT, LIVE, D, U };
enum PMode { GAIN, LOG, SQRT, BLOCK };
enum SMode { DEGREE, COUPON, WEIGHTED, MIXED, FIXED };
constexpr array<string,4> p_names={"gain","log","sqrt","block"};
constexpr array<string,5> s_names={"degree","coupon","weighted","mixed","fixed"};
constexpr array<int,9> boundaries={0,1,10,25,50,75,90,99,100};

struct Board {
    int n, B;
    vector<uint8_t> rank;
    vector<int> vertices, offset, divisors, upper, lg, rt;
    vector<int64_t> coupon;
    array<int,16> ranked{};

    Board(int n, int B): n(n), B(B), rank(n+1), offset(n+2), upper(n+1), coupon(n+1) {
        vector<int> spf(n+1), primes;
        int highest=0;
        for (int x=2; x<=n; ++x) {
            if (!spf[x]) {
                spf[x]=x;
                primes.push_back(x);
            }
            const int p=spf[x], y=x/p;
            offset[x+1]=offset[x];
            if (p>B && (y==1 || (rank[y] && spf[y]!=p))) {
                const int r=rank[y]+1;
                rank[x]=r;
                highest=max(highest,r);
                ++ranked[r];
                vertices.push_back(x);
                offset[x+1]+=(1<<r)-2;
            }
            for (int d: primes) {
                if (d>p || d>n/x) break;
                spf[x*d]=d;
            }
        }
        divisors.resize(offset.back());
        vector<int> ds;
        ds.reserve(1<<highest);
        for (int x: vertices) {
            if (rank[x]==1) continue;
            ds.assign(1,1);
            for (int y=x; y>1; y/=spf[y]) {
                const int k=int(ds.size()), p=spf[y];
                for (int j=0;j<k;++j) ds.push_back(ds[j]*p);
            }
            if (ds.back()!=x || int(ds.size())!=(1<<rank[x])) throw logic_error("divisor mask");
            const int unit=coupon_price(rank[x]);
            copy(ds.begin()+1,ds.end()-1,divisors.begin()+offset[x]);
            for (auto it=ds.begin()+1; it!=ds.end()-1; ++it) {
                ++upper[*it];
                coupon[*it]+=unit;
            }
        }
        int max_up=0;
        for (int x: vertices) max_up=max(max_up,upper[x]);
        lg.resize(max_up+1);
        rt.resize(max_up+1);
        for (int j=0;j<=max_up;++j) {
            lg[j]=int(lround(16*log2(1.0+j)));
            rt[j]=int(lround(8*sqrt(double(j))));
        }
    }

    static int coupon_price(int r) {
        const int d=(1<<r)-1;
        return (65536+d/2)/d;
    }

    span<const int> ds(int x) const {
        return span(divisors).subspan(offset[x],offset[x+1]-offset[x]);
    }
};

struct Minima {
    vector<int> heap, index;
    const vector<int64_t>& key;

    Minima(int n,const vector<int64_t>& key): index(n+1,-1), key(key) {}
    bool better(int a,int b) const {return key[a]==key[b] ? a<b : key[a]>key[b];}
    void assign(int i,int x) {heap[i]=x;index[x]=i;}
    void fix(int x) {
        int i=index[x];
        if (i && better(x,heap[(i-1)/4])) {
            while (i && better(x,heap[(i-1)/4])) {
                assign(i,heap[(i-1)/4]);
                i=(i-1)/4;
            }
        } else {
            const int k=int(heap.size());
            while (4*i+1<k) {
                int best=4*i+1;
                for (int j=best+1;j<min(4*i+5,k);++j)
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
        const int i=index[x],y=heap.back();
        index[x]=-1;
        heap.pop_back();
        if (x!=y) {assign(i,y);fix(y);}
    }
    void clear() {heap.clear();fill(index.begin(),index.end(),-1);}
};

struct SPlan {
    SMode early, late;
    int percent;
    string name;
};

struct Phase {
    int p_plies=0, s_plies=0, p_points=0, s_points=0, p_primes=0, s_primes=0;
    int p_prime_moves=0, s_prime_moves=0;
};

struct Match {
    const Board& b;
    int n, size, left;
    PMode p_mode;
    SMode s_mode;
    SPlan s_plan;
    bool p_first, trace;
    int ply=0, p_score=0, first_p=0, first_s=0, phase=0, switch_before_s=0, switch_assigned=0;
    vector<Color> color;
    vector<int> up, down, weight, marked, min_slot, removed, changed;
    vector<int64_t> key, weighted_upset;
    vector<pair<int,int64_t>> updates;
    Minima minima;
    priority_queue<pair<int64_t,int>> maxima;
    array<Phase,8> phases{};
    array<int,16> rank_p{}, rank_s{};

    Match(const Board& b,PMode p,SPlan s,bool p_first,bool trace)
        : b(b), n(b.n), size(int(b.vertices.size())), left(size), p_mode(p), s_mode(s.early),
          s_plan(move(s)), p_first(p_first), trace(trace), color(n+1,OUT), up(b.upper),
          down(n+1), weight(n+1), marked(n+1), min_slot(n+1,-1), key(n+1), weighted_upset(n+1),
          minima(n,key) {
        vector<pair<int64_t,int>> initial;
        initial.reserve(size);
        for (int x: b.vertices) {color[x]=LIVE;down[x]=int(b.ds(x).size());}
        for (int x: b.vertices) if (!up[x]) initial.emplace_back(p_key(x),x);
        maxima=priority_queue<pair<int64_t,int>>(less<pair<int64_t,int>>(),move(initial));
        reset_minima();
    }

    bool repriced() const {return s_mode==WEIGHTED || s_mode==MIXED;}
    bool weighted() const {return repriced() || s_mode==FIXED;}

    int64_t p_key(int x) const {
        if (p_mode==GAIN) return 1+down[x];
        int64_t value=32*(1+down[x]);
        for (int d: b.ds(x)) if (color[d]==LIVE) {
            int64_t threat;
            if (p_mode==LOG) threat=b.lg[up[d]];
            else if (p_mode==SQRT) threat=b.rt[up[d]];
            else threat=int64_t(up[d])*up[d];
            value+=threat>>(b.rank[d]-1);
        }
        return value;
    }

    int s_weight(int x) const {
        if (s_mode==FIXED) return Board::coupon_price(b.rank[x]);
        const int d=down[x]+1;
        return (65536+d/2)/d;
    }

    int64_t s_key(int x) const {
        if (s_mode==DEGREE) return 1+up[x];
        if (s_mode==COUPON) {
            if (!up[x]) return 0;
            return (int64_t(1)<<60)+(int64_t(b.rank[x]==1)<<59)+b.coupon[x];
        }
        if (s_mode==MIXED && b.rank[x]==1)
            return weighted_upset[x]+min(b.coupon[x],int64_t(16384)*up[x]);
        return weighted_upset[x];
    }

    void add_minimum(int x) {
        if (weighted()) {
            int64_t value=weight[x];
            for (int y=2*x;y<=n;y+=x) if (color[y]==LIVE) value+=weight[y];
            weighted_upset[x]=value;
        }
        key[x]=s_key(x);
        minima.add(x);
    }

    void reset_minima() {
        minima.clear();
        if (weighted())
            for (int x: b.vertices) if (color[x]==LIVE) weight[x]=s_weight(x);
        for (int x: b.vertices) if (color[x]==LIVE && !down[x]) add_minimum(x);
    }

    int choose_p() {
        while (!maxima.empty()) {
            auto [bound,x]=maxima.top();
            if (color[x]!=LIVE) {maxima.pop();continue;}
            const auto now=p_key(x);
            if (now>bound) throw logic_error("P key increased");
            if (now!=bound) {maxima.pop();maxima.emplace(now,x);continue;}
            return x;
        }
        throw logic_error("no live maximum");
    }

    int choose_s() {
        if (s_mode!=s_plan.late && int64_t(size-left)*100>=int64_t(size)*s_plan.percent) {
            s_mode=s_plan.late;
            switch_before_s=ply+1;
            switch_assigned=size-left;
            reset_minima();
        }
        if (minima.heap.empty()) throw logic_error("no live minimum");
        return minima.heap.front();
    }

    void touch(int x) {
        if (marked[x]!=ply) {marked[x]=ply;changed.push_back(x);}
    }

    void mark_min(int x,int64_t delta=0) {
        if (min_slot[x]<0) {
            min_slot[x]=int(updates.size());
            updates.emplace_back(x,delta);
        } else updates[min_slot[x]].second+=delta;
    }

    void change_weight(int x,int delta) {
        if (!delta) return;
        for (int d: b.ds(x)) if (minima.index[d]>=0) mark_min(d,delta);
    }

    void claim(int x,Color c) {
        if (color[x]!=LIVE) return;
        color[x]=c;
        --left;
        if (minima.index[x]>=0) minima.erase(x);
        removed.push_back(x);
        auto& phase_stat=phases[phase];
        if (c==D) {
            ++p_score;
            ++rank_p[b.rank[x]];
            ++phase_stat.p_points;
            if (b.rank[x]==1) ++phase_stat.p_primes;
        } else {
            ++rank_s[b.rank[x]];
            ++phase_stat.s_points;
            if (b.rank[x]==1) ++phase_stat.s_primes;
        }
    }

    void play(bool p,int x) {
        if (color[x]!=LIVE || (p ? up[x] : down[x])) throw logic_error("illegal endpoint");
        ++ply;
        while (phase+1<int(phases.size()) &&
               int64_t(size-left)*100>=int64_t(size)*boundaries[phase+1]) ++phase;
        auto& phase_stat=phases[phase];
        if (p) {
            if (!first_p) first_p=x;
            ++phase_stat.p_plies;
            if (b.rank[x]==1) ++phase_stat.p_prime_moves;
        } else {
            if (!first_s) first_s=x;
            ++phase_stat.s_plies;
            if (b.rank[x]==1) ++phase_stat.s_prime_moves;
        }
        removed.clear();
        changed.clear();
        updates.clear();
        claim(x,p?D:U);
        if (p) {
            for (int d: b.ds(x)) claim(d,D);
            for (int d: removed) for (int y=2*d;y<=n;y+=d) if (color[y]==LIVE) {
                --down[y];
                touch(y);
            }
            if (repriced()) for (int y: changed) {
                const int next=s_weight(y);
                change_weight(y,next-weight[y]);
                weight[y]=next;
            }
        } else {
            for (int y=2*x;y<=n;y+=x) claim(y,U);
            for (int y: removed) {
                if (weighted()) change_weight(y,-weight[y]);
                for (int d: b.ds(y)) if (color[d]==LIVE) {
                    --up[d];
                    touch(d);
                }
            }
            for (int y: changed) {
                if (!up[y]) maxima.emplace(p_key(y),y);
                if (minima.index[y]>=0 && s_mode!=WEIGHTED && s_mode!=FIXED) mark_min(y);
            }
        }
        for (auto [y,delta]: updates) {
            min_slot[y]=-1;
            weighted_upset[y]+=delta;
            key[y]=s_key(y);
            minima.fix(y);
        }
        if (p) for (int y: changed) if (!down[y]) add_minimum(y);
        if (trace) {
            sort(removed.begin(),removed.end());
            cout<<"T,"<<ply<<','<<(p?'P':'S')<<','<<x;
            for (int y: removed) cout<<','<<y;
            cout<<'\n';
        }
    }

    void run() {
        bool p=p_first;
        while (left) {play(p,p ? choose_p() : choose_s());p=!p;}
        const string id=to_string(n)+','+to_string(b.B)+','+(p_first?"P":"S")+','+
           p_names[p_mode]+','+s_plan.name;
        cout<<"M,"<<id<<','<<size<<','<<p_score<<','<<ply<<','<<first_p<<','<<first_s<<','
            <<switch_before_s<<','<<switch_assigned<<'\n';
        for (int i=1;i<int(rank_p.size());++i) if (b.ranked[i])
            cout<<"R,"<<id<<','<<i<<','<<b.ranked[i]<<','<<rank_p[i]<<','<<rank_s[i]<<'\n';
        for (int i=0;i<int(phases.size());++i) {
            const auto& t=phases[i];
            cout<<"H,"<<id<<','<<boundaries[i]<<','<<boundaries[i+1]<<','<<t.p_plies<<','<<t.s_plies
                <<','<<t.p_points<<','<<t.s_points<<','<<t.p_primes<<','<<t.s_primes<<','
                <<t.p_prime_moves<<','<<t.s_prime_moves<<'\n';
        }
    }
};

template<class A>
int named(const A& names,const string& text) {
    const auto it=find(names.begin(),names.end(),text);
    if (it==names.end()) throw invalid_argument("unknown policy: "+text);
    return int(it-names.begin());
}

SPlan splan(const string& name) {
    const auto at=name.find(':');
    if (at==string::npos) {
        const auto m=SMode(named(s_names,name));
        return {m,m,0,name};
    }
    const auto mid=name.find(':',at+1);
    if (mid==string::npos) throw invalid_argument("S plan syntax: early:percent:late");
    const int percent=stoi(name.substr(at+1,mid-at-1));
    if (percent<=0 || percent>=100) throw invalid_argument("switch percent");
    return {SMode(named(s_names,name.substr(0,at))),SMode(named(s_names,name.substr(mid+1))),percent,name};
}

int main(int argc,char** argv) {
    if (argc<6 || argc>7) {
        cerr<<"Usage: squarefree N default|B P|S p_policy s_policy|all [trace]\n";
        return 1;
    }
    const int n=stoi(argv[1]);
    const int B=string(argv[2])=="default" ? int(floor(log(log(double(n))))) : stoi(argv[2]);
    const string starter=argv[3], p=argv[4], s=argv[5];
    if (n<2 || n>10000000 || B>=n || (starter!="P" && starter!="S") ||
        (argc==7 && string(argv[6])!="trace")) throw invalid_argument("match");
    const auto start=chrono::steady_clock::now();
    const Board board(n,B);
    const auto pm=PMode(named(p_names,p));
    if (s=="all") for (int i=DEGREE;i<=MIXED;++i)
        Match(board,pm,splan(s_names[i]),starter=="P",argc==7).run();
    else Match(board,pm,splan(s),starter=="P",argc==7).run();
    cerr<<n<<' '<<B<<' '<<starter<<' '<<p<<' '<<s<<": "
        <<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" s\n";
}
