#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <queue>
#include <span>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using weight=unsigned __int128;

struct Partition {vector<int> owner,roots;};
struct Board {
    int n;
    vector<int> spf,omega,offset,divs,deepest,parent;
    map<int,Partition> partitions;
    Board(int n):n(n),spf(n+1),omega(n+1),offset(n+2),deepest(n+1,1),parent(n+1) {
        for(int d=2;d<=n;d++){
            if(!spf[d]) for(int z=d;z<=n;z+=d) if(!spf[z]) spf[z]=d;
            omega[d]=1+omega[d/spf[d]];
            for(int z=2*d;z<=n;z+=d) ++offset[z+1];
        }
        for(int x=0;x<=n;++x) offset[x+1]+=offset[x];
        divs.resize(offset.back());
        auto cur=offset;
        for(int d=2;d<=n;++d) for(int z=2*d;z<=n;z+=d) divs[cur[z]++]=d;
        build_tree(1);
    }
    span<const int> ds(int x) const {return span(divs).subspan(offset[x],offset[x+1]-offset[x]);}
    void build_tree(int b) {
        int q=n/b;
        auto [it,added]=partitions.try_emplace(q);
        Partition& part=it->second;
        if(added){
            part.owner.resize(q+1);
            for(int t=2;t<=q;++t) if(!part.owner[t] && int64_t(t)*spf[t]>q){
                part.roots.push_back(t);
                for(int y=t;y<=q;y+=t){
                    if(part.owner[y]) throw logic_error("self-rough root overlap");
                    part.owner[y]=t;
                }
            }
        }
        for(int t:part.roots){
            int child=b*t;
            parent[child]=b;
            for(int x=child;x<=n;x+=child) deepest[x]=child;
            build_tree(child);
        }
    }
};

#include "presweep.hpp"

struct Buckets {
    vector<int> head,next,prev,key;
    int hi=0,lo;
    Buckets(int n):head(n+1),next(n+1),prev(n+1),key(n+1,-1),lo(n+1){}
    void erase(int x){
        int k=key[x];
        if(prev[x]) next[prev[x]]=next[x]; else head[k]=next[x];
        if(next[x]) prev[next[x]]=prev[x];
        key[x]=-1;
    }
    void insert(int x,int k){
        next[x]=head[k];prev[x]=0;
        if(head[k]) prev[head[k]]=x;
        head[k]=x;key[x]=k;
        hi=max(hi,k); if(k)lo=min(lo,k);
    }
    void dec(int x){int v=key[x];erase(x);insert(x,v-1);}
    int maximum(){while(hi && !head[hi]) --hi;return head[hi];}
    int min_positive(){
        while(lo<=hi && !head[lo])++lo;
        return lo<=hi?head[lo]:0;
    }
};

struct Fan {
    const Board& b;
    bool nested;
    int k,r,base,size,remaining=0,tail;
    weight score_unit=1,bank=0;
    vector<weight> wt,h,cond;
    vector<char> marked,dirty;
    vector<int> touched,tree;
    Fan(const Board& b,int k,bool nested):b(b),nested(nested),k(k),r(nested?32:(1<<k)-2),
            base(nested?2:r+2),size(1),tail(b.n),wt(b.n+1),h(b.n+1),cond(b.n+1),
            marked(b.n+1),dirty(b.n+1) {
        while(size<=b.n)size*=2;
        for(int j=0;j<r;j++)score_unit*=base;
        tree.resize(size*2);
        for(int x=b.n/2+1;x<=b.n;x++) if(target(x)){
            wt[x]=nested ? weight(1)<<(r-b.ds(x).size()) : 1;
            bank+=wt[x];
            ++remaining;
            for(int d:b.ds(x)) h[d]+=wt[x];
        }
        for(int i=0;i<=b.n;++i) tree[size+i]=i;
        for(int i=size-1;i>0;--i) tree[i]=better(tree[2*i],tree[2*i+1]);
    }
    bool target(int x) const {
        return x>b.n/2 && (nested ? b.ds(x).size()<=unsigned(r) : b.omega[x]==k);
    }
    int better(int a,int c) const {return h[a]!=h[c] ? (h[a]>h[c]?a:c) : min(a,c);}
    void touch(int x){if(!dirty[x]){dirty[x]=1;touched.push_back(x);}}
    void flush(){
        for(int x:touched){
            dirty[x]=0;
            for(int j=(size+x)/2;j;j/=2) tree[j]=better(tree[2*j],tree[2*j+1]);
        }
        touched.clear();
    }
    void erased(int x){
        if(!wt[x]) return;
        bank-=wt[x];
        for(int d:b.ds(x)) if(!marked[d]){h[d]-=wt[x];touch(d);}
        wt[x]=0;--remaining;
    }
    void capture(int x){
        if(!wt[x]) return;
        for(int d:b.ds(x)) if(!marked[d]){
            marked[d]=1;h[d]=0;touch(d);
            for(int t=(b.n/2/d+1)*d;t<=b.n;t+=d) if(wt[t]){
                weight delta=wt[t]*(base-1);
                bank+=delta;
                for(int e:b.ds(t)) if(!marked[e]){h[e]+=delta;touch(e);}
                wt[t]+=delta;
            }
        }
    }
    int choose(const vector<int>& danger,bool audit){
        if(!remaining) return 0;
        flush();
        int v=tree[1];
        if(audit){
            for(int d=2;d<=b.n;d++){
                weight sum=0;
                if(!marked[d]) for(int t=2*d;t<=b.n;t+=d) sum+=wt[t];
                if(sum!=h[d] || h[d]>h[v]) throw logic_error("fan star invariant");
            }
        }
        if(!h[v]){
            while(tail>=2 && !wt[tail]) --tail;
            return tail;
        }
        vector<int> family,seen,selected{v};
        for(int t=(b.n/2/v+1)*v;t<=b.n;t+=v) if(wt[t]) family.push_back(t);
        for(;;){
            int best=0;
            for(int t:family) for(int d:b.ds(t)) if(!marked[d] &&
                    find(selected.begin(),selected.end(),d)==selected.end()){
                if(!cond[d]) seen.push_back(d);
                cond[d]+=wt[t];
            }
            if(nested){
                for(int d:seen) if(cond[d]>cond[best] || (cond[d]==cond[best] && d<best)) best=d;
                if(best) selected.push_back(best);
            }else{
                for(int d:seen) if(cond[d]*(r+1)>h[v]*r) selected.push_back(d);
            }
            for(int d:seen) cond[d]=0;
            seen.clear();
            if(nested && best){
                erase_if(family,[&](int t){return t%best!=0;});
                continue;
            }
            break;
        }
        int chosen=0; int64_t best=-1;
        for(int t:family){
            if(!all_of(selected.begin(),selected.end(),[&](int d){return t%d==0;})) continue;
            int64_t score=0;for(int d:b.ds(t))score+=max(0,danger[d]);
            if(score>best || (score==best && t>chosen)){best=score;chosen=t;}
        }
        if(!chosen)throw logic_error("empty selector intersection");
        return chosen;
    }
};

struct Game {
    const Board& b;
    string p,s;
    int n,top,prime=2,small=2,left,moves=0,roots_fired=0,local_moves=0,last_short=0;
    bool audit,trace,telemetry;
    vector<char> live;
    Buckets degree;
    unique_ptr<Buckets> upq;
    vector<int> up,remaining,sweep_idx,active_idx,active_path,plays,newly_safe;
    unique_ptr<Fan> fan;
    unique_ptr<PreSweep> pre;
    priority_queue<pair<int64_t,int>> burners,target_kills;
    vector<int> asset;
    vector<int64_t> kill_value;
    array<int,5> init{},scored_p{},scored_s{};
    Game(const Board& b,string p,string s,string mode):b(b),p(p),s(s),n(b.n),top(n),left(n-1),
            audit(mode=="audit"),trace(mode=="trace"),telemetry(mode=="telemetry"),live(n+1,1),degree(n),up(n+1),remaining(n+1),sweep_idx(n+1),active_idx(n+1){
        live[0]=live[1]=0;
        if(s=="divkill") upq=make_unique<Buckets>(n);
        for(int x=2;x<=n;x++){
            up[x]=n/x-1;
            degree.insert(x,up[x]+b.ds(x).size());
            if(upq)upq->insert(x,up[x]);
            if(x>n/2 && b.omega[x]<=4)++init[b.omega[x]];
            for(int y=b.deepest[x];y;y=b.parent[y])++remaining[y];
        }
        if(p=="nested")fan=make_unique<Fan>(b,0,true);
        else if(p.starts_with("fan"))fan=make_unique<Fan>(b,p.back()-'0',false);
        if(s.starts_with("presweep_") || s.starts_with("pretop_"))pre=make_unique<PreSweep>(b,s);
        if(p.starts_with("burn"))for(int x=n/2+1;x<=n;x++) burners.emplace(burn_score(x),x);
        if(s=="topkill" || s=="rare"){
            asset.resize(n+1);kill_value.resize(n+1);
            for(int x=n/2+1;x<=n;x++){
                asset[x]=s=="rare" ? 4096/(1+b.ds(x).size()) : 1;
                for(int d:b.ds(x))kill_value[d]+=asset[x];
            }
            for(int d=2;d<=n/2;d++)if(kill_value[d]) target_kills.emplace(kill_value[d],-d);
        }
    }
    int64_t burn_score(int x) const {
        int64_t sum=0;
        for(int d:b.ds(x))if(live[d]){
            int64_t u=up[d];
            sum+=p=="burnsq"?u*u:(p=="burnsqrt"?int64_t(std::sqrt(double(u))*1024):u);
        }
        return sum;
    }
    void decrement(int x){
        degree.dec(x);
        if(telemetry && x>n/2 && !degree.key[x])newly_safe.push_back(x);
    }
    void erase_vertex(int x){
        if(!live[x])return;
        live[x]=0;--left;
        degree.erase(x);
        if(upq)upq->erase(x);
        if(fan)fan->erased(x);
        for(int d:b.ds(x))if(live[d]){
            --up[d];decrement(d);if(upq)upq->dec(d);
            if(!asset.empty())kill_value[d]-=asset[x];
        }
        for(int y=2*x;y<=n;y+=x)if(live[y])decrement(y);
        for(int y=b.deepest[x];y;y=b.parent[y])--remaining[y];
    }
    int low_degree(){int v=degree.min_positive();return v?v:largest();}
    int largest(){while(top>=2 && !live[top])--top;return top;}
    int pro(){
        if(fan){int v=fan->choose(degree.key,audit);if(v)return v;return low_degree();}
        if(p=="largest")return largest();
        if(p=="lowdeg")return low_degree();
        if(p.starts_with("burn")){
            while(!burners.empty()){
                auto [bound,x]=burners.top();burners.pop();
                if(!live[x])continue;
                auto now=burn_score(x);
                if(now!=bound){burners.emplace(now,x);continue;}
                if(now)return x;
                break;
            }
            return low_degree();
        }
        throw invalid_argument(p);
    }
    void pre_pro(int x){
        active_path.clear();
        for(int node=1;;){
            int t=b.partitions.at(n/node).owner[x/node];
            if(!t || live[node*t])break;
            node*=t;active_path.push_back(node);
        }
    }
    int local_max(int node) const {
        int q=n/node,best=0,high=-1;
        for(int i=1;i<=q;i++)if(live[node*i]){
            int deg=(i>1 && live[node]);
            for(int d:b.ds(i))deg+=live[node*d];
            for(int d=2*i;d<=q;d+=i)deg+=live[node*d];
            if(deg>high){high=deg;best=node*i;}
        }
        return best;
    }
    int sweep(int node,int path,bool recursive){
        if(!remaining[node])return 0;
        if(pre){
            int r=pre->choose(node,live);
            if(r>0)return r;
            if(r<0)path=-1;
        }
        if(node!=1 && !recursive)return local_max(node);
        auto const& rs=b.partitions.at(n/node).roots;
        if(path>=0 && path<int(active_path.size())){
            int child=active_path[path];
            if(remaining[child] && (!pre || !pre->deferred[child])){
                int v=sweep(child,path+1,recursive);
                if(v)return v;
            }
        }
        int& i=sweep_idx[node];
        while(i<int(rs.size()) && (!live[node*rs[i]] || (pre && pre->deferred[node*rs[i]])))++i;
        if(i<int(rs.size()))return node*rs[i];
        int& j=active_idx[node];
        while(j<int(rs.size()) && (!remaining[node*rs[j]] || (pre && pre->deferred[node*rs[j]])))++j;
        if(j<int(rs.size()))return sweep(node*rs[j],-1,recursive);
        return node==1 ? degree.maximum() : local_max(node);
    }
    int shorten(){
        if(s=="maxdeg")return degree.maximum();
        if(s=="divkill"){
            int v=upq->maximum();
            return upq->hi ? v : degree.maximum();
        }
        if(s=="prime"){
            while(prime<=n && (b.spf[prime]!=prime || !live[prime]))++prime;
            if(prime<=n)return prime;
            while(small<=n && !live[small])++small;
            return small;
        }
        if(s=="topkill" || s=="rare"){
            while(!target_kills.empty()){
                auto [cached,neg]=target_kills.top();target_kills.pop();
                int d=-neg;
                if(!live[d])continue;
                if(kill_value[d]!=cached){
                    if(kill_value[d])target_kills.emplace(kill_value[d],neg);
                    continue;
                }
                return d;
            }
            return degree.maximum();
        }
        if(pre || s=="root" || s=="rootlocal" || s=="hybrid"){
            int x=sweep(1,0,s!="rootlocal");
            if(s=="hybrid"){
                int g=degree.maximum();
                if(degree.key[g]>2*degree.key[x]+1)return g;
            }
            return x;
        }
        throw invalid_argument(s);
    }
    void play(int x,bool short_turn){
        if(x<2 || x>n || !live[x])throw logic_error("illegal move");
        if(telemetry)newly_safe.clear();
        if(trace)cerr<<(short_turn?'S':'P')<<" "<<x<<"\n";
        if(audit){
            for(int y:plays)if(y%x==0 || x%y==0)throw logic_error("not an antichain");
            plays.push_back(x);
        }
        int root=b.partitions.at(n).owner[x];
        if(short_turn && root){
            if(root==x)++roots_fired;else ++local_moves;
        }
        if(x>n/2 && b.omega[x]<=4)++(short_turn?scored_s:scored_p)[b.omega[x]];
        if(!short_turn){
            if(pre || s=="root" || s=="rootlocal" || s=="hybrid")pre_pro(x);
            if(pre)pre->note(x);
            if(fan)fan->capture(x);
            if(telemetry){
                int dv=0,pd=0,strong=0,strong_p=0,phantom=0;int64_t sq=0,psq=0,ghost_sq=0;
                for(int d:b.ds(x))if(live[d]){
                    int64_t z=int64_t(up[d])*up[d];sq+=z;++dv;
                    if(b.spf[d]==d){++pd;psq+=z;}
                    else {
                        bool all_dead=true;
                        for(int v=d;v>1;v/=b.spf[v])if(live[b.spf[v]]){all_dead=false;break;}
                        if(all_dead){++phantom;ghost_sq+=z;}
                    }
                    if(up[d]>strong){strong=up[d];strong_p=d;}
                }
                cerr<<moves/2+1<<","<<x<<","<<b.omega[x]<<","<<dv<<","<<pd<<","<<up[x]
                    <<","<<strong_p<<","<<strong<<","<<sq<<","<<left<<","<<last_short
                    <<","<<psq<<","<<phantom<<","<<ghost_sq;
            }
        }
        if(fan && fan->wt[x])fan->bank+=fan->score_unit;
        erase_vertex(x);
        for(int d:b.ds(x))erase_vertex(d);
        for(int y=2*x;y<=n;y+=x)erase_vertex(y);
        if(telemetry && !short_turn)
            cerr<<","<<count_if(newly_safe.begin(),newly_safe.end(),[&](int v){return live[v];})<<"\n";
        if(short_turn)last_short=x;
        ++moves;
    }
    void verify() const {
        for(int x=2;x<=n;x++){
            bool legal=true;
            for(int y:plays)if(x%y==0 || y%x==0){legal=false;break;}
            if(legal!=bool(live[x]))throw logic_error("legal mask");
            if(!legal)continue;
            int mult=0,total=0;
            for(int y=2;y<=n;y++)if(y!=x && live[y]){
                mult+=y%x==0;total+=y%x==0 || x%y==0;
            }
            if(degree.key[x]!=total || up[x]!=mult)throw logic_error("degree mismatch");
        }
    }
    void run(int opening=0){
        if(telemetry)cerr<<"P_turn,x,Omega,live_divs,live_prime_divs,live_multiples,strongest_div,strongest_up,squared_mass,live,previous_S,prime_squared_mass,composites_all_primes_dead,all_dead_squared_mass,new_safe_upper\n";
        weight before=0;
        while(left){
            bool is_s=moves%2;
            if(fan && !is_s)before=fan->bank;
            if(audit)verify();
            play(is_s?shorten():(opening && !moves?opening:pro()),is_s);
            if(remaining[1]!=left)throw logic_error("live count");
            if(fan && (is_s || !left) && fan->bank<before)throw logic_error("round bank decreased");
        }
        if(audit)verify();
    }
};

int main(int argc,char** argv){
    if(argc<4 || argc>6){cerr<<"arena N P|base|all S|base|all [run|audit|trace|telemetry] [burn opening]\n";return 2;}
    int n=atoi(argv[1]);if(n<2)return 2;
    vector<string> ps={"fan2","fan3","fan4","nested","burn","lowdeg","largest"};
    vector<string> ss={"maxdeg","divkill","prime","root","rootlocal","hybrid"};
    auto subset=[](vector<string>& names,const vector<string>& extras,string selection){
        if(selection=="base")return;
        names.insert(names.end(),extras.begin(),extras.end());
        if(selection=="all")return;
        if(find(names.begin(),names.end(),selection)==names.end())throw invalid_argument(selection);
        names={selection};
    };
    subset(ps,{"burnsq","burnsqrt"},argv[2]);
    string sn=argv[3];
    if(sn.starts_with("presweep_") || sn.starts_with("pretop_"))ss={sn};
    else subset(ss,{"topkill","rare"},sn);
    string mode=argc>=5?argv[4]:"run";
    if(mode!="run" && mode!="audit" && mode!="trace" && mode!="telemetry")throw invalid_argument(mode);
    int open=argc==6?atoi(argv[5]):0;
    if(argc==6 && (open<2 || open>n || ps.size()!=1 || !ps[0].starts_with("burn")))throw invalid_argument("forced burn opening");
    Board b(n);
    cout<<"n,P,S,length,root_fires,S_cone_nonroot,F2,P2,S2,F3,P3,S3,F4,P4,S4,seconds,pre_top,pre_local,pre_good,pre_last_good,pre_deferred\n";
    for(const auto& p:ps)for(const auto& s:ss){
        auto start=chrono::steady_clock::now();
        Game game(b,p,s,mode);
        game.run(open);
        double secs=chrono::duration<double>(chrono::steady_clock::now()-start).count();
        cout<<n<<","<<p<<","<<s<<","<<game.moves<<","<<game.roots_fired<<","<<game.local_moves;
        for(int k=2;k<=4;k++)cout<<","<<game.init[k]<<","<<game.scored_p[k]<<","<<game.scored_s[k];
        cout<<","<<secs;
        if(game.pre)cout<<","<<game.pre->top_moves<<","<<game.pre->local_moves<<","<<game.pre->top_tracked
                        <<","<<game.pre->last_top_tracked<<","<<game.pre->top_deferred;
        else cout<<",0,0,0,0,0";
        cout<<endl;
    }
}
