#include <boost/multiprecision/cpp_int.hpp>
#include <functional>
#include <sstream>
#include <string>
#include <tuple>

#define A3_WIDE
#define main a3_integer_main
#include "../a3-empirical/exact.cpp"
#undef main

using namespace std;
using boost::multiprecision::cpp_int;

struct Label {
    cpp_int z;
    string name;
    int band, i;
};
struct Term {
    cpp_int z;
    vector<unsigned char> e;
};
struct Simplex {
    int M, loose=0;
    bool sf;
    cpp_int budget;
    vector<Label> labels;
    vector<Term> v, core;
    Solver g;
    U full;
    Simplex(int m,bool squarefree,int lg):M(m),sf(squarefree),g(2,lg){}

    void custom(const string& spec){
        budget=cpp_int(1)<<M;
        istringstream in(spec);string item;
        int i=0;
        while(getline(in,item,':')){
            ++i;
            for(int j=0;j<stoi(item);++j)
                labels.push_back({cpp_int(1)<<i,to_string(i)+"."+to_string(j+1),i,j});
        }
        if(i!=M)throw invalid_argument("expected M label multiplicities");
    }
    void arithmetic(int n,int exact_small){
        budget=boost::multiprecision::pow(cpp_int(n),M);
        vector<int> composite(n+1);
        vector<cpp_int> scale(M+1,1);
        for(int i=1;i<=M;++i)scale[i]=scale[i-1]*n;
        int j=1;
        for(int p=2;p<=n;++p)if(!composite[p]){
            for(int64_t a=int64_t(p)*p;a<=n;a+=p)composite[a]=1;
            cpp_int z=boost::multiprecision::pow(cpp_int(p),M);
            while(scale[j]<z)++j;
            if(p>exact_small)z=scale[j];
            labels.push_back({z,to_string(p),p<=exact_small?-p:j,p});
        }
    }
    void build(){
        if(labels.empty()){full=0;g.sz=0;return;}
        sort(labels.begin(),labels.end(),[](const auto&a,const auto&b){
            return tie(a.z,a.band,a.i)<tie(b.z,b.band,b.i);
        });
        cpp_int smallest=labels.front().z;
        auto end=remove_if(labels.begin(),labels.end(),[&](const Label& a){
            return a.z*smallest>budget;
        });
        loose=labels.end()-end;labels.erase(end,labels.end());
        int k=labels.size(),low=0;
        while(low<k && labels[low].z*labels[low].z<=budget)++low;
        Term t{1,vector<unsigned char>(k)};
        function<void(int)> gen=[&](int i){
            core.push_back(t);
            if(core.size()>SIZE+1)throw length_error("core exceeds 256; not solved");
            for(int j=i;j<low;++j){
                cpp_int z=t.z*labels[j].z;
                if(z>budget)break;
                ++t.e[j];swap(z,t.z);gen(j+sf);swap(z,t.z);--t.e[j];
            }
        };
        gen(0);
        sort(core.begin(),core.end(),[](const auto&a,const auto&b){
            return tie(a.z,a.e)<tie(b.z,b.e);
        });
        v.assign(core.begin()+1,core.end());
        g.fibers.clear();g.core_end=v.size();
        for(int i=low;i<k;++i){
            int start=v.size();
            for(auto a:core){
                a.z*=labels[i].z;
                if(a.z>budget)break;
                ++a.e[i];v.push_back(move(a));
            }
            if(v.size()>SIZE)throw length_error("board after isolated labels exceeds 256; not solved");
            g.fibers.emplace_back(start,v.size()-start);
        }
        g.sz=v.size();
        if(g.fibers.size()>64 || any_of(g.fibers.begin(),g.fibers.end(),[](auto f){return f.second>30;})){
            g.fibers.clear();g.core_end=g.sz;
        }
        full=ones(g.sz);
        g.nb.fill(0);g.chain.fill(0);
        for(int i=0;i<g.sz;++i)for(int j=0;j<g.sz;++j){
            bool a=true,b=true,chain=true;
            for(int d=0;d<k;++d){
                a&=v[i].e[d]<=v[j].e[d];b&=v[j].e[d]<=v[i].e[d];
                if(d)chain&=v[i].e[d]==v[j].e[d];
            }
            if(a||b)g.nb[i]|=bit(j);
            if(chain)g.chain[i]|=bit(j);
        }
        iota(g.order_s.begin(),g.order_s.end(),0);g.order_p=g.order_s;
        auto pscore=[&](int x){
            int score=0;
            for(U a=g.nb[x]&~bit(x);a;a&=a-1){
                int y=first(a),d=count(g.nb[y]);
                if(v[y].z<v[x].z)score+=d*d;
            }
            return score;
        };
        sort(g.order_s.begin(),g.order_s.begin()+g.sz,[&](int a,int b){
            return count(g.nb[a])>count(g.nb[b]);
        });
        sort(g.order_p.begin(),g.order_p.begin()+g.sz,[&](int a,int b){return pscore(a)>pscore(b);});
        reverse_copy(g.order_s.begin(),g.order_s.begin()+g.sz,g.order_pack.begin());
    }
    int eval(U m,bool s,int neutral){
        int lo=0,hi=count(m)+(neutral&1);
        while(lo<hi){
            int k=(lo+hi+1)/2;
            if(g.at_least(m,neutral&1,s,k))lo=k;else hi=k-1;
        }
        return (neutral&~1)+lo;
    }
    string name(int i)const{
        string a;
        for(size_t j=0;j<labels.size();++j)if(auto e=v[i].e[j]){
            if(!a.empty())a+='*';
            a+=labels[j].name;
            if(e>1)a+="^"+to_string(e);
        }
        return a;
    }
};

int main(int argc,char**argv) try{
    if(argc!=7 && argc!=8){
        cerr<<"simplex M (labels b1:b2:...:bM | real N) EXACT_SMALL (powers|sf) (values|spectrum) [TT_LOG2]\n";return 2;
    }
    int m=stoi(argv[1]),small=stoi(argv[4]);
    string mode=argv[2],spec=argv[3],shape=argv[5],out=argv[6];
    if(m<1 || m>128 || (shape!="powers" && shape!="sf"))throw invalid_argument("M/shape");
    Simplex h(m,shape=="sf",argc==8?stoi(argv[7]):19);
    if(mode=="real")h.arithmetic(stoi(spec),small);
    else if(mode=="labels")h.custom(spec);else throw invalid_argument("mode");
    h.build();
    string id=to_string(m)+","+mode+","+spec+","+to_string(small)+","+shape;
    if(out=="values"){
        int p=h.eval(h.full,false,h.loose),s=h.eval(h.full,true,h.loose);
        cout<<id<<","<<h.g.sz+h.loose<<","<<h.loose<<","<<p<<","<<s<<","<<h.g.nodes<<"\n";
    }else if(out=="spectrum"){
        for(int s:{0,1}){
            for(int i=0;i<h.g.sz;++i)cout<<id<<","<<(s?"S":"P")<<","<<h.name(i)<<",1,"
                <<1+h.eval(h.full&~h.g.nb[i],!s,h.loose)<<"\n";
            if(h.loose)cout<<id<<","<<(s?"S":"P")<<",isolated_label,"<<h.loose<<","
                <<1+h.eval(h.full,!s,h.loose-1)<<"\n";
        }
    }else throw invalid_argument("output");
}catch(const exception&e){cerr<<e.what()<<"\n";return 2;}
