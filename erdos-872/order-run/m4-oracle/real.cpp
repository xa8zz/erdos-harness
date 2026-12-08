#include <iomanip>
#include <limits>
#include <sstream>
#include <tuple>

#define main a3_arena_main
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#include "../a3-empirical/arena.cpp"
#pragma GCC diagnostic pop
#undef main

static vector<string> split(const string& s,char sep){
    vector<string> v;istringstream in(s);string t;
    while(getline(in,t,sep))v.push_back(t);
    return v;
}

static double number(const string&s){return s.starts_with("neg")?-stod(s.substr(3)):stod(s);}
static string base_s(const string&s){
    if(!s.starts_with("w-"))return s;
    auto flags=split(s,'~');
    if(split(flags[0],'-').size()==7)return "pretop_1_49";
    for(auto f:flags)if(f.starts_with("x")){
        if(f[1]=='t')return "topkill";
        if(f[1]=='p')return "prime";
        if(f[1]=='d')return "divkill";
        if(f[1]=='m')return "maxdeg";
        if(f[1]=='r')return "presweep_1_49";
        throw invalid_argument("fallback policy");
    }
    return "maxdeg";
}

struct Match:Game {
    string P,S,scope,source,targets;
    bool custom_p=false,custom_s=false,dynam=false,prime_rivals=false,high_rivals=false;
    int limit=0,pre_turns=0,round_s=0;
    int switch_from=1,switch_to=0;
    double pen=0,beta=0,offset_s=1,root=0,logbias=0;
    vector<int> topup,exposed,stamp_t,stamp_d;
    vector<double> term,bonus,mult;
    vector<int64_t> wt,unit,Sval,cap;
    priority_queue<pair<double,int>> ph,sh;
    vector<int> prefix,deleted,touched,changed;
    int look=0,sim_id=0,look_p=0;
    double anticipated=0,reply_comp=1;
    vector<int> sim_dead,sim_mark,sim_delta,sim_up,sim_nodes,sim_del;
    vector<double> potential;
    priority_queue<pair<double,int>> beliefs;
    vector<pair<double,int>> replies;
    int firstP=0,firstS=0,interior=0,protected_composites=0;
    bool trace_events=false,stats_mode=false,same_band=true;
    double synergy=0;
    vector<int> bands;
    array<array<int64_t,8>,12> counts{};
    Match(const Board& b,string pp,string ss,vector<int> pref,bool traces)
        :Game(b,pp.starts_with("p-")?"largest":pp,base_s(ss),
              "run"),P(pp),S(ss),prefix(move(pref)),trace_events(traces){
        custom_p=P.starts_with("p-");custom_s=S.starts_with("w-");
        if(custom_p){
            auto flags=split(P,'~');
            auto a=split(flags[0],'-');
            if(a.size()!=6)throw invalid_argument("p-scope-(u|t)-power-penalty-composite_weight");
            scope=a[1];source=a[2];pen=stod(a[4]);
            if(scope!="t" && scope!="a" && scope[0]!='i' && scope[0]!='u')throw invalid_argument("P scope");
            if(source!="u" && source!="t")throw invalid_argument("threat source");
            dynam=scope[0]=='u';
            limit=(dynam || scope[0]=='i')?stoi(scope.substr(1)):n;
            term.resize(n+1);bonus.resize(n+1,1);exposed.resize(n+1);
            auto power=stod(a[3]),comp=stod(a[5]);
            for(int j=1;j<=n;++j)term[j]=pow(double(j),power);
            string shape="flat";
            for(size_t j=1;j<flags.size();++j){
                auto f=flags[j];
                if(f.starts_with("b") || f.starts_with("c")){
                    auto args=split(f.substr(1),':');
                    double w=stod(args.at(0));synergy=stod(args.at(1));same_band=f[0]=='b';
                    bands.resize(n+1);
                    for(int q=2;q<=n;++q)if(b.spf[q]==q)bands[q]=int(floor(log(log(double(q)))/w));
                }else shape=f;
            }
            for(int j=2;j<=n;++j)if(b.spf[j]!=j){
                int distinct=0;
                if(shape!="flat")for(int y=j;y>1;){
                    int p=b.spf[y];while(y%p==0)y/=p;++distinct;
                }
                if(shape=="flat")bonus[j]=comp;
                else if(shape=="pp")bonus[j]=distinct>1?comp:1;
                else if(shape=="ord")bonus[j]=pow(comp,b.omega[j]-1);
                else if(shape=="dist")bonus[j]=pow(comp,distinct-1);
                else throw invalid_argument("P weight shape");
            }
            if(source=="t"){
                topup.resize(n+1);
                for(int x=n/2+1;x<=n;++x)for(int d:b.ds(x))++topup[d];
            }
            vector<pair<double,int>> items;
            for(int x=2;x<=n;++x)if(eligible(x)){
                items.emplace_back(pscore(x),x);exposed[x]=1;
            }
            ph=decltype(ph)(less<pair<double,int>>{},move(items));
        }
        if(custom_s){
            auto flags=split(S,'~');
            auto a=split(flags[0],'-');
            if(a.size()!=6 && a.size()!=7)throw invalid_argument("w-(t|m|a)-power-offset-rootboost-logbias[-presweep_turns]");
            targets=a[1];beta=number(a[2]);offset_s=stod(a[3]);root=stod(a[4]);
            logbias=number(a[5]);
            for(size_t j=1;j<flags.size();++j){
                prime_rivals|=flags[j]=="pr";
                high_rivals|=flags[j]=="hi";
                if(flags[j].starts_with("x")){
                    auto bounds=split(flags[j].substr(2),':');
                    switch_from=stoi(bounds.at(0));switch_to=stoi(bounds.at(1));
                }
                if(flags[j].starts_with("v")){
                    auto args=split(flags[j].substr(1),':');
                    look=stoi(args.at(0));
                    potential.resize(n+1);
                    double a=number(args.at(1)),offset=args.size()>2?stod(args[2]):1;
                    for(int d=0;d<=n;++d)potential[d]=pow(1+d/offset,-a);
                    sim_dead.resize(n+1);sim_mark.resize(n+1);sim_delta.resize(n+1);sim_up.resize(n+1);
                }
                if(flags[j].starts_with("a")){
                    auto args=split(flags[j].substr(1),':');
                    look_p=stoi(args.at(0));anticipated=stod(args.at(1));reply_comp=stod(args.at(2));
                }
            }
            if(look_p){
                if(!look)throw invalid_argument("anticipated reply requires a potential shortlist");
                for(int x=n/2+1;x<=n;++x)beliefs.emplace(reply_score(x,false),x);
            }
            if(a.size()==7)pre_turns=stoi(a[6]);
            if(targets!="m" && targets!="a" && targets!="t")throw invalid_argument("target scope");
            stamp_t.resize(n+1);stamp_d.resize(n+1);
            wt.resize(n+1);Sval.resize(n+1);cap.resize(n+1);mult.resize(n+1);
            unit.resize(n+1);
            for(int d=0;d<=n;++d){
                double z=65536*pow((offset_s+1)/(offset_s+d),beta);
                if(z>1e14)z=1e14;
                unit[d]=llround(z);
            }
            const auto& part=b.partitions.at(n);
            for(int x=2;x<=n;++x){
                mult[x]=pow(log1p(x),logbias)*(1+root*(part.owner[x]==x));
                for(size_t j=1;j<flags.size();++j){
                    const auto&f=flags[j];
                    if(f=="pr" || f=="hi" || f.starts_with("v") || f.starts_with("x") || f.starts_with("a"))continue;
                    if(f[0]=='p'){if(b.spf[x]==x)mult[x]*=stod(f.substr(1));}
                    else if(f[0]=='q'){
                        int y=x;while(y%b.spf[x]==0)y/=b.spf[x];
                        if(y==1)mult[x]*=stod(f.substr(1));
                    }
                    else if(f[0]=='e'){if(b.omega[x]==2)mult[x]*=stod(f.substr(1));}
                    else throw invalid_argument("S slot multiplier");
                }
                wt[x]=weight_at(x);
                for(int d:b.ds(x))adjust(d,wt[x]);
            }
            for(int x=2;x<=n;++x)raise(x);
        }
    }
    void adjust(int d,int64_t diff){
        if(diff>0 && Sval[d]>numeric_limits<int64_t>::max()-diff)
            throw overflow_error("custom price exceeds signed 64-bit capacity");
        Sval[d]+=diff;
    }
    bool eligible(int x)const{
        if(scope=="t")return x>n/2;
        if(scope=="a")return true;
        return (dynam?up[x]:n/x-1)<=limit;
    }
    double pscore(int x)const{
        const auto& threat=source=="t"?topup:up;
        double v=0;
        array<int,16> pr;int k=0;
        for(int d:b.ds(x))if(live[d]){
            auto wd=term[threat[d]]*bonus[d];
            v+=wd;
            if(synergy && b.spf[d]==d){
                for(int i=0;i<k;++i)if((bands[d]==bands[pr[i]])==same_band)
                    v+=synergy*sqrt(wd*term[threat[pr[i]]]);
                pr[k++]=d;
            }
        }
        return v/(1+pen*(n/x-1));
    }
    int choose_p(){
        if(!custom_p)return pro();
        while(!ph.empty()){
            auto [v,x]=ph.top();ph.pop();
            if(!live[x])continue;
            double z=pscore(x);
            if(z!=v){ph.emplace(z,x);continue;}
            if(z>0)return x;
            ph.emplace(0,x);break;
        }
        return low_degree();
    }
    int64_t weight_at(int x)const{
        if(!live[x] || (targets=="m" && up[x]) || (targets=="t" && x<=n/2))return 0;
        int rivals=degree.key[x]-(targets=="a"?0:up[x]);
        if(prime_rivals){
            rivals=0;
            for(int y=x;y>1;){
                int q=b.spf[y];while(y%q==0)y/=q;
                rivals+=q!=x && live[q];
            }
        }
        if(high_rivals)rivals=int(b.ds(x).size());
        return unit[rivals];
    }
    void raise(int d){
        if(live[d] && Sval[d]>cap[d]){
            cap[d]=Sval[d];sh.emplace(double(cap[d])*mult[d],-d);
        }
    }
    double reply_score(int x,bool simulated)const{
        if(simulated && sim_dead[x]==sim_id)return 0;
        double z=0;
        for(int d:b.ds(x))if(live[d] && (!simulated || sim_dead[d]!=sim_id)){
            double u=up[d]-(simulated && sim_mark[d]==sim_id ? sim_up[d] : 0);
            z+=u*u*(b.spf[d]==d?1:reply_comp);
        }
        return z;
    }
    void best_replies(){
        replies.clear();
        while(!beliefs.empty() && int(replies.size())<look_p){
            auto [bound,x]=beliefs.top();beliefs.pop();
            if(!live[x])continue;
            double v=reply_score(x,false);
            if(v!=bound){beliefs.emplace(v,x);continue;}
            if(!v){beliefs.emplace(v,x);break;}
            replies.emplace_back(v,x);
        }
        for(auto a:replies)beliefs.push(a);
    }
    double drop(int x){
        ++sim_id;sim_nodes.clear();sim_del.clear();
        auto die=[&](int y){if(live[y]){sim_dead[y]=sim_id;sim_del.push_back(y);}};
        die(x);for(int d:b.ds(x))die(d);for(int t=2*x;t<=n;t+=x)die(t);
        auto cut=[&](int y,int lost_multiple){
            if(!live[y] || sim_dead[y]==sim_id)return;
            if(sim_mark[y]!=sim_id){sim_mark[y]=sim_id;sim_delta[y]=sim_up[y]=0;sim_nodes.push_back(y);}
            ++sim_delta[y];sim_up[y]+=lost_multiple;
        };
        double net=0;
        for(int y:sim_del){
            net+=potential[degree.key[y]];
            for(int d:b.ds(y))cut(d,1);
            for(int t=2*y;t<=n;t+=y)cut(t,0);
        }
        for(int y:sim_nodes)net+=potential[degree.key[y]]-potential[degree.key[y]-sim_delta[y]];
        if(look_p){
            double worst=0;
            for(auto [_,y]:replies)worst=max(worst,reply_score(y,true));
            net-=anticipated*sqrt(worst);
        }
        return net;
    }
    int choose_s(){
        ++round_s;
        if(!custom_s)return shorten();
        if(round_s>=switch_from && round_s<=switch_to)return shorten();
        if(round_s<=pre_turns){
            int q=pre->choose(1,live);
            if(q>0)return q;
        }
        vector<pair<double,int>> shortlist;
        while(!sh.empty()){
            auto [bound,neg]=sh.top();sh.pop();int d=-neg;
            if(!live[d] || bound!=double(cap[d])*mult[d])continue;
            if(cap[d]!=Sval[d]){
                cap[d]=Sval[d];
                if(cap[d])sh.emplace(double(cap[d])*mult[d],neg);
                continue;
            }
            if(bound && !look)return d;
            if(bound){
                shortlist.emplace_back(bound,neg);
                if(int(shortlist.size())==look)break;
            }
        }
        if(!shortlist.empty()){
            if(look_p)best_replies();
            int best=-shortlist[0].second;
            double val=drop(best);
            for(size_t k=1;k<shortlist.size();++k){
                int x=-shortlist[k].second;
                double z=drop(x);
                if(z>val+1e-9){best=x;val=z;}
            }
            for(auto [key,neg]:shortlist)if(-neg!=best)sh.emplace(key,neg);
            return best;
        }
        return degree.maximum();
    }
    void before(int x){
        deleted.clear();touched.clear();changed.clear();
        deleted.push_back(x);
        for(int d:b.ds(x))if(live[d])deleted.push_back(d);
        for(int t=2*x;t<=n;t+=x)if(live[t])deleted.push_back(t);
        auto touch=[&](int t){
            if(live[t] && stamp_t[t]!=moves+1){
                stamp_t[t]=moves+1;touched.push_back(t);
            }
        };
        for(int v:deleted){
            if(!topup.empty() && v>n/2)for(int d:b.ds(v))if(live[d])--topup[d];
            if(!custom_s)continue;
            touch(v);
            if(targets!="t")for(int d:b.ds(v))touch(d);
            if(beta!=0){
                int begin=targets=="t"?((n/2)/v+1)*v:2*v;
                for(int j=max(2*v,begin);j<=n;j+=v)touch(j);
            }
        }
    }
    void after(){
        if(dynam){
            for(int y:deleted)for(int d:b.ds(y))if(live[d] && !exposed[d] && eligible(d)){
                exposed[d]=1;ph.emplace(pscore(d),d);
            }
        }
        if(!custom_s)return;
        for(int x:touched){
            int64_t w=weight_at(x),diff=w-wt[x];
            if(!diff)continue;
            wt[x]=w;
            for(int d:b.ds(x))if(live[d]){
                adjust(d,diff);
                if(stamp_d[d]!=moves){stamp_d[d]=moves;changed.push_back(d);}
            }
        }
        for(int d:changed)raise(d);
    }
    void simulate(bool starts_s){
        while(left){
            bool is_s=bool(moves%2)^starts_s;
            int x;
            if(size_t(moves)<prefix.size()){
                if(is_s)++round_s;
                x=prefix[moves];
            }else x=is_s?choose_s():choose_p();
            if(x<2 || x>n || !live[x])throw invalid_argument("illegal forced/policy move at ply "+to_string(moves));
            if(!is_s){
                if(!firstP)firstP=x;
                interior+=(x<=n/2);
                for(int d:b.ds(x))protected_composites+=(live[d] && b.spf[d]!=d);
            }else if(!firstS)firstS=x;
            if(stats_mode){
                int turn=moves/2+1,phase=0;
                for(int k=10;turn>k && phase<5;k*=10)++phase;
                auto& a=counts[phase*2+is_s];++a[0];
                int pr=0,comp=0,same=0;int prev=-999;
                for(int d:b.ds(x))if(live[d]){
                    if(b.spf[d]==d){
                        ++pr;
                        int band=int(floor(log(log(double(d)))/log(2.)));
                        same|=prev==band;prev=band;a[5]+=up[d]>=2;
                    }else ++comp;
                }
                a[1]+=pr;a[2]+=(pr>=2);a[3]+=same;a[4]+=comp;
                a[6]+=(up[x]==0);a[7]+=(x<=n/2);
            }
            if(trace_events)cerr<<(is_s?'S':'P')<<" "<<x<<"\n";
            bool track=dynam || !topup.empty() || custom_s;
            if(track)before(x);
            play(x,is_s);
            if(track)after();
        }
    }
};

int main(int argc,char**argv) try{
    if(argc<5 || argc>7){
        cerr<<"real N P[,P...] S[,S...] P|S|both [forced prefix separated by : or none] [trace]\n";
        return 2;
    }
    int n=stoi(argv[1]);if(n<2)throw invalid_argument("n");
    auto ps=split(argv[2],','),ss=split(argv[3],',');
    string starter=argv[4],pref=argc>5?argv[5]:"none";
    vector<int> prefix;
    if(pref!="none")for(auto x:split(pref,':'))prefix.push_back(stoi(x));
    Board board(n);
    for(const auto&p:ps)for(const auto&s:ss)for(bool a:{false,true}){
        if(starter!="both" && starter!=(a?"S":"P"))continue;
        auto t=chrono::steady_clock::now();
        Match g(board,p,s,prefix,argc==7 && string(argv[6])=="trace");
        g.stats_mode=argc==7 && string(argv[6])=="stats";g.simulate(a);
        cout<<n<<","<<p<<","<<s<<","<<(a?"S":"P")<<","<<pref<<","<<g.moves<<","<<g.firstP
            <<","<<g.firstS<<","<<g.interior<<","<<g.protected_composites<<","
            <<fixed<<setprecision(4)<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;
        if(g.stats_mode)for(int j=0;j<12;++j)if(g.counts[j][0]){
            cerr<<n<<","<<p<<","<<s<<","<<(a?"S":"P")<<","<<(j%2?"S":"P")<<","<<j/2;
            for(auto v:g.counts[j])cerr<<","<<v;
            cerr<<"\n";
        }
    }
}catch(const exception&e){cerr<<e.what()<<"\n";return 2;}
