#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U=std::uint64_t;
using Both=std::array<int,2>;
int pc(U x){return std::popcount(x);}
int pop(U& x){int i=std::countr_zero(x);x&=x-1;return i;}
U bit(int i){return U(1)<<i;}
U mix(U x){
    x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;
    return x^(x>>31);
}
struct Entry{U mask; unsigned char bank,p,s,valid;};
struct Exhausted{};
struct Solver{
    int n,B,policy;
    U seed=0,primes=0,visited=0,limit;
    int bank=0;
    std::vector<int> x,isolated;
    std::vector<U> d,u;
    std::vector<Entry> memo;
    Solver(int n_,int B_,int policy_,int lg,U limit_):n(n_),B(B_),policy(policy_),limit(limit_),memo(U(1)<<lg){
        std::vector<int> rad(n+1,1),spf(n+1,0),sf;
        for(int p=2;p<=n;++p)if(!spf[p]){
            for(int i=p;i<=n;i+=p){if(!spf[i])spf[i]=p;rad[i]*=p;}
        }
        for(int i=2;i<=n;++i)if(rad[i]==i && spf[i]>B)sf.push_back(i);
        for(int i:sf){
            bool lone=true;
            for(int j:sf)if(i!=j && (i%j==0||j%i==0)){lone=false;break;}
            if(lone){++bank;isolated.push_back(i);}
            else x.push_back(i);
        }
        if(x.size()>64)throw Exhausted{};
        for(int i=0;i<(int)x.size();++i){
            U down=0,up=0;
            for(int j=0;j<(int)x.size();++j){
                if(x[i]%x[j]==0)down|=bit(j);
                if(x[j]%x[i]==0)up|=bit(j);
            }
            if(x[i]==spf[x[i]])primes|=bit(i);
            d.push_back(down);u.push_back(up);seed|=bit(i);
        }
    }
    Both decide(U m,int b){
        U maxes=0,mins=0;
        int free=b;
        for(U a=m;a;){
            int i=pop(a);U t=bit(i);
            bool max=(m&u[i])==t,min=(m&d[i])==t;
            if(max && min){m^=t;++free;continue;}
            if(max)maxes|=t;
            if(min)mins|=t;
        }
        int paid=free/2; b=free%2;
        if(!m)return {paid+b,paid};
        auto& old=memo[mix(m^(U(b)*0x9e3779b97f4a7c15ULL))&(memo.size()-1)];
        if(old.valid && old.mask==m && old.bank==b)return {old.p+paid,old.s+paid};
        if(++visited>limit)throw Exhausted{};
        int p=-1,s=10000;
        if(b){auto h=decide(m,0);p=1+h[1];s=h[0];}
        if(policy==1 && (mins&primes))mins&=primes;
        if(policy==2 && mins)mins&=~mins+1;
        if(policy==3 || policy==4 || policy==5){
            U best=0,second=0;int hi=-1,next=-1;
            for(U a=mins;a;){
                int i=pop(a),v=pc(u[i]&(policy==4?seed:m));
                if(v>hi){next=hi;second=best;hi=v;best=bit(i);}
                else if(v==hi)best|=bit(i);
                else if(v>next){next=v;second=bit(i);}
                else if(v==next)second|=bit(i);
            }
            mins=best|(policy==5?second:0);
        }
        for(U a=maxes;a;){
            int i=pop(a);p=std::max(p,pc(d[i]&m)+decide(m&~d[i],b)[1]);
        }
        for(U a=mins;a;){
            int i=pop(a);s=std::min(s,decide(m&~u[i],b)[0]);
        }
        old={m,(unsigned char)b,(unsigned char)p,(unsigned char)s,1};
        return {p+paid,s+paid};
    }
};
struct Opt{int n;U after;int b,p,gain,free,restricted;bool admitted;};
void trace(Solver& g,Solver& h,int side){
    U m=g.seed;int b=g.bank;
    while(true){
        auto gv=g.decide(m,b)[side],hv=h.decide(m,b)[side];
        if(gv>=hv)throw std::logic_error("lost strict gap");
        U primes=0,mins=0;
        for(U a=m;a;){
            int i=pop(a);
            if((g.d[i]&m)==bit(i) && (g.u[i]&m)!=bit(i)){
                mins|=bit(i);primes|=bit(i)&g.primes;
            }
        }
        U admitted=mins;
        if(h.policy==1 && primes)admitted=primes;
        if(h.policy==2 && admitted)admitted&=~admitted+1;
        if(h.policy>=3){
            int hi=-1,next=-1;U top=0,second=0;
            for(U a=mins;a;){
                int i=pop(a);int v=pc(g.u[i]&(h.policy==4?g.seed:m));
                if(v>hi){next=hi;second=top;hi=v;top=bit(i);}
                else if(v==hi)top|=bit(i);
                else if(v>next){next=v;second=bit(i);}
                else if(v==next)second|=bit(i);
            }
            admitted=top|(h.policy==5?second:0);
        }
        std::vector<Opt> opts;
        auto add=[&](int n,U mm,int bb,int gain,bool allowed){
            opts.push_back({n,mm,bb,side,gain,gain+g.decide(mm,bb)[1-side],gain+h.decide(mm,bb)[1-side],allowed});
        };
        for(U a=m;a;){
            int i=pop(a);U d=m&g.d[i],u=m&g.u[i],k=bit(i);
            if(side==0 && u==k)add(g.x[i],m&~d,b,pc(d),true);
            if(side==1 && d==k)add(g.x[i],m&~u,b,0,u==k||(k&admitted));
        }
        if(b)add(g.isolated[b-1],m,b-1,1-side,true);
        std::sort(opts.begin(),opts.end(),[](auto a,auto o){return a.n<o.n;});
        int fi=10000;
        if(side)for(auto z:opts)if(z.admitted)fi=std::min(fi,z.free);
        if(side && fi>gv){
            std::cout<<"forced S state: unconstrained="<<gv<<" restricted-next-only="<<fi<<" restricted-all="<<hv<<"\n";
            for(auto z:opts)std::cout<<z.n<<':'<<z.free<<':'<<z.restricted<<':'<<z.admitted<<' ';
            std::cout<<std::endl;
            return;
        }
        bool moved=false;
        for(auto z:opts)if(z.admitted && (side?z.free==gv:z.restricted==hv)){
            std::cout<<(side?'S':'P')<<z.n<<"["<<gv<<','<<hv<<"] ";
            m=z.after;b=z.b;side=1-side;moved=true;break;
        }
        if(!moved)throw std::logic_error("no driver");
    }
}
int main(int argc,char** argv){
    if(argc!=4 && argc!=5)return 2;
    int policy=std::atoi(argv[1]),lg=std::atoi(argv[2]);
    U cap=std::strtoull(argv[3],nullptr,10);
    if(policy<0||policy>5||lg<1||lg>25)return 2;
    std::cout<<"n,B,policy,active,isolated,P,S,visited\n";
    for(int n,B;std::cin>>n>>B;){
        try{
            Solver g(n,B,policy,lg,cap);
            if(argc==5){
                Solver h(n,B,0,lg,cap);
                trace(h,g,std::atoi(argv[4]));
                continue;
            }
            auto out=g.decide(g.seed,g.bank);
            std::cout<<n<<','<<B<<','<<policy<<','<<g.x.size()<<','<<g.bank<<','<<out[0]<<','<<out[1]<<','<<g.visited<<std::endl;
        }catch(Exhausted&){}
    }
    return 0;
}
