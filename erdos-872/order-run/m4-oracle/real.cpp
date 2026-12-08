#include <iomanip>
#include <sstream>
#include <tuple>

#define main a3_arena_main
#include "../a3-empirical/arena.cpp"
#undef main

static vector<string> split(const string& s,char sep){
    vector<string> v;istringstream in(s);string t;
    while(getline(in,t,sep))v.push_back(t);
    return v;
}

struct Match:Game {
    string P,S,scope,source,targets;
    bool custom_p=false,custom_s=false,dynam=false;
    int limit=0,pre_turns=0,round_s=0;
    double pen=0,beta=0,offset_s=1,root=0,logbias=0;
    vector<int> topup,exposed,stamp_t,stamp_d;
    vector<double> term,bonus,mult;
    vector<int64_t> wt,unit,Sval,cap;
    priority_queue<pair<double,int>> ph,sh;
    vector<int> prefix,deleted,touched,changed;
    int firstP=0,firstS=0,interior=0,protected_composites=0;
    bool trace_events=false;
    Match(const Board& b,string pp,string ss,vector<int> pref,bool traces)
        :Game(b,pp.starts_with("p-")?"largest":pp,
              ss.starts_with("w-")?(split(ss,'-').size()==7?"pretop_1_49":"maxdeg"):ss,
              "run"),P(pp),S(ss),prefix(move(pref)),trace_events(traces){
        custom_p=P.starts_with("p-");custom_s=S.starts_with("w-");
        if(custom_p){
            auto a=split(P,'-');
            if(a.size()!=6)throw invalid_argument("p-scope-(u|t)-power-penalty-composite_weight");
            scope=a[1];source=a[2];pen=stod(a[4]);
            if(scope!="t" && scope!="a" && scope[0]!='i' && scope[0]!='u')throw invalid_argument("P scope");
            if(source!="u" && source!="t")throw invalid_argument("threat source");
            dynam=scope[0]=='u';
            limit=(dynam || scope[0]=='i')?stoi(scope.substr(1)):n;
            term.resize(n+1);bonus.resize(n+1,1);exposed.resize(n+1);
            auto power=stod(a[3]),comp=stod(a[5]);
            for(int j=1;j<=n;++j)term[j]=pow(double(j),power);
            for(int j=2;j<=n;++j)if(b.spf[j]!=j)bonus[j]=comp;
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
            auto a=split(S,'-');
            if(a.size()!=6 && a.size()!=7)throw invalid_argument("w-(t|m|a)-power-offset-rootboost-logbias[-presweep_turns]");
            targets=a[1];beta=stod(a[2]);offset_s=stod(a[3]);root=stod(a[4]);
            logbias=stod(a[5]);
            if(a.size()==7)pre_turns=stoi(a[6]);
            if(targets!="m" && targets!="a" && targets!="t")throw invalid_argument("target scope");
            stamp_t.resize(n+1);stamp_d.resize(n+1);
            wt.resize(n+1);Sval.resize(n+1);cap.resize(n+1);mult.resize(n+1);
            unit.resize(n+1);
            for(int d=0;d<=n;++d)unit[d]=llround(65536*pow((offset_s+1)/(offset_s+d),beta));
            const auto& part=b.partitions.at(n);
            for(int x=2;x<=n;++x){
                mult[x]=pow(log1p(x),logbias)*(1+root*(part.owner[x]==x));
                wt[x]=weight_at(x);
                for(int d:b.ds(x))Sval[d]+=wt[x];
            }
            for(int x=2;x<=n;++x)raise(x);
        }
    }
    bool eligible(int x)const{
        if(scope=="t")return x>n/2;
        if(scope=="a")return true;
        return (dynam?up[x]:n/x-1)<=limit;
    }
    double pscore(int x)const{
        const auto& threat=source=="t"?topup:up;
        double v=0;
        for(int d:b.ds(x))if(live[d])v+=term[threat[d]]*bonus[d];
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
        return unit[rivals];
    }
    void raise(int d){
        if(live[d] && Sval[d]>cap[d]){
            cap[d]=Sval[d];sh.emplace(double(cap[d])*mult[d],-d);
        }
    }
    int choose_s(){
        ++round_s;
        if(!custom_s)return shorten();
        if(round_s<=pre_turns){
            int q=pre->choose(1,live);
            if(q>0)return q;
        }
        while(!sh.empty()){
            auto [bound,neg]=sh.top();sh.pop();int d=-neg;
            if(!live[d] || bound!=double(cap[d])*mult[d])continue;
            if(cap[d]!=Sval[d]){
                cap[d]=Sval[d];
                if(cap[d])sh.emplace(double(cap[d])*mult[d],neg);
                continue;
            }
            if(bound)return d;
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
                Sval[d]+=diff;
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
        Match g(board,p,s,prefix,argc==7 && string(argv[6])=="trace");g.simulate(a);
        cout<<n<<","<<p<<","<<s<<","<<(a?"S":"P")<<","<<pref<<","<<g.moves<<","<<g.firstP
            <<","<<g.firstS<<","<<g.interior<<","<<g.protected_composites<<","
            <<fixed<<setprecision(4)<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;
    }
}catch(const exception&e){cerr<<e.what()<<"\n";return 2;}
