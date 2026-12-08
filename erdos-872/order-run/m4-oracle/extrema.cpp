#define A3_WIDE
#define main a3_integer_main
#include "../a3-empirical/exact.cpp"
#undef main
#include <string>

struct Extremal:Solver {
    bool maxP,minS;
    int tiers=0;
    char priority='u';
    std::array<U,SIZE> higher{},lower{};
    Extremal(int n,int lg,std::string rule):Solver(n,lg),maxP(rule=="P" || rule=="PS"),
        minS(rule=="S" || rule=="PS"){
        if(rule.size()>2 && rule[1]==':'){
            priority=rule[0];tiers=std::stoi(rule.substr(2));minS=true;
            if((priority!='u' && priority!='m' && priority!='e') || tiers<1)
                throw std::invalid_argument("priority must be u:K, m:K or e:K, K>=1");
        }
        for(int i=0;i<sz;++i)for(int j=0;j<sz;++j)if(i!=j && (nb[i]&bit(j))){
            if(value[j]>value[i])higher[i]|=bit(j);else lower[i]|=bit(j);
        }
    }
    bool eligible(U m,int i,bool s)const{
        return s?(!minS || !(m&lower[i])):(!maxP || !(m&higher[i]));
    }
    U tier_mask(U m)const{
        std::array<int,SIZE> score;score.fill(-1);
        std::array<int,SIZE+1> freq{};
        U maxima=0,accessible=0;
        if(priority!='u')for(U a=m;a;a&=a-1){
            int i=first(a);
            if(!(higher[i]&m))maxima|=bit(i);
            if(count(lower[i]&m)==1)accessible|=bit(i);
        }
        for(U a=m;a;a&=a-1){
            int i=first(a);if(lower[i]&m)continue;
            int v=count(higher[i]&m);
            if(priority=='m')v=count(higher[i]&maxima);
            if(priority=='e')v=count(higher[i]&maxima&accessible);
            score[i]=v;++freq[v];
        }
        int left=tiers,cutoff=0;
        for(int v=sz;v>=0;--v)if(freq[v] && !--left){cutoff=v;break;}
        U out=0;
        for(U a=m;a;a&=a-1){
            int i=first(a);if(score[i]>=cutoff)out|=bit(i);
        }
        return out;
    }
    int terminal(U m,int pass,bool s)const{
        int base=pass,h=0,spread[SIZE/2+1];
        for(U rem=m;rem;){
            int i=first(rem);U adj=nb[i]&m&~bit(i);
            if(!adj)return -1;
            U comp=(nb[first(adj)]|nb[i])&m;
            int p=-1,v=SIZE;
            for(U parts=comp;parts;){
                int j=first(parts);
                U a=nb[j]&m&~bit(j);
                if(a&~comp)return -1;
                U part=comp&~a;
                if(part&~parts)return -1;
                bool okp=false,oks=false;
                for(U c=part;c;c&=c-1){
                    int e=first(c);
                    if((nb[e]&m&~bit(e))!=a)return -1;
                    okp|=eligible(m,e,false);oks|=eligible(m,e,true);
                }
                if(okp)p=std::max(p,count(part));
                if(oks)v=std::min(v,count(part));
                parts&=~part;
            }
            if(p<v)return -1;
            base+=v;spread[h++]=p-v;rem&=~comp;
        }
        std::sort(spread,spread+h,std::greater<>());
        for(int i=s;i<h;i+=2)base+=spread[i];
        return base;
    }
    bool query(U m,int pass,bool s,int k){
        ++nodes;pass+=strip(m);k-=pass&~1;pass&=1;
        if(!m)return pass>=k;
        if(k<=1+pass)return true;
        if(k>count(m)+pass)return false;
        m=canonical(m);u64 lo=u64(m),hi=u64(m>>64),xlo=u64(m>>128),xhi=u64(m>>192);
        int flag=1+2*s+pass;
        u64 h=mix(lo^mix(hi+u64(flag)*0x9e3779b97f4a7c15ULL));
        h=mix(h^mix(xlo)^mix(xhi+1));
        Entry& item=tt[h&(tt.size()-1)];
        auto match=[&](){return item.flags==flag && item.lo==lo && item.hi==hi && item.xlo==xlo && item.xhi==xhi;};
        bool hit=match();
        int lb=hit?item.lower:1+pass,ub=hit?item.upper:count(m)+pass;
        if(k<=lb)return true;
        if(k>ub)return false;
        if(!hit){
            int exact=tiers?-1:terminal(m,pass,s);
            if(exact>=0)lb=ub=exact;
            else {
                U used=0,left=m;int packing=0,cover=0;
                for(int z=0;z<sz;++z){
                    int i=order_pack[z];if(!(m&bit(i)))continue;
                    U c=m&nb[i];
                    if(!(c&used)){++packing;used|=c;}
                    if(left&bit(i)){++cover;left&=~chain[i];}
                }
                lb=pass+packing;ub=pass+cover;
            }
        }
        bool ans=k<=lb;
        if(k>lb && k<=ub){
            ans=s;
            U a=representatives(m);
            if(s && tiers)a&=tier_mask(m);
            const auto& ord=s?order_s:order_p;
            for(int z=0;z<sz;++z){
                int i=ord[z];
                if(!(a&bit(i)) || !eligible(m,i,s))continue;
                bool child=query(m&~nb[i],pass,!s,k-1);
                if(child!=s){ans=child;break;}
            }
            if(ans==s && pass)ans=query(m,0,!s,k-1);
        }
        if(ans)lb=std::max(lb,k);else ub=std::min(ub,k-1);
        if(match()){lb=std::max<int>(lb,item.lower);ub=std::min<int>(ub,item.upper);}
        item={lo,hi,xlo,xhi,(uint8_t)flag,(uint16_t)lb,(uint16_t)ub};
        return ans;
    }
    int val(U m,bool s){
        int lo=0,hi=count(m);
        while(lo<hi){int k=(lo+hi+1)/2;if(query(m,0,s,k))lo=k;else hi=k-1;}
        return lo;
    }
};

int main(int argc,char**argv){
    if((argc==5 || argc==6) && std::string(argv[1])=="certS"){
        std::string rule=argc==6?argv[5]:"S";
        int n=std::stoi(argv[2]);Extremal g(n,std::stoi(argv[3]),rule);int i,p,s;
        if(!g.minS || g.maxP)throw std::invalid_argument("certified lower premise requires S-only restriction");
        int low=std::stoi(argv[4]);
        while(std::cin>>i>>p>>s){
            if(i<low || i>n)continue;
            U m=0;for(int j=0;j<g.sz;++j)if(g.value[j]<=i)m|=bit(j);
            g.nodes=0;
            int pv=g.query(m,0,false,p+1)?g.val(m,false):p;
            int sv=g.query(m,0,true,s+1)?g.val(m,true):s;
            std::cout<<i<<","<<rule<<","<<pv<<","<<sv<<","<<g.nodes<<std::endl;
        }
        return 0;
    }
    if(argc>=5 && std::string(argv[1])=="position"){
        int n=std::stoi(argv[2]);Extremal g(n,18,argv[3]);U m=ones(g.sz);
        for(int j=4;j<argc;++j){
            int v=std::stoi(argv[j]);
            auto it=std::find(g.value.begin(),g.value.begin()+g.sz,v);
            if(it==g.value.begin()+g.sz || !(m&bit(it-g.value.begin())))throw std::invalid_argument("prefix");
            m&=~g.nb[it-g.value.begin()];
        }
        std::cout<<n<<","<<argv[3]<<","<<g.val(m,false)<<","<<g.val(m,true)<<","<<g.nodes<<"\n";
        return 0;
    }
    if(argc<4 || argc>6){std::cerr<<"extrema FIRST LAST P|S|PS|none [TT_SIZE_LOG2] [step]\n";return 2;}
    int first_n=std::stoi(argv[1]),n=std::stoi(argv[2]);
    Extremal g(n,argc>4?std::stoi(argv[4]):20,argv[3]);
    for(int q=first_n;q<=n;q+=argc>5?std::stoi(argv[5]):1){
        U m=0;for(int i=0;i<g.sz;++i)if(g.value[i]<=q)m|=bit(i);
        g.nodes=0;int p=g.val(m,false),s=g.val(m,true);
        std::cout<<q<<","<<argv[3]<<","<<p<<","<<s<<","<<g.nodes<<std::endl;
    }
}
