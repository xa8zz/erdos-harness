#define main shortener_menu_main
#include "shortener.cpp"
#undef main

struct LineEntry{U m;int b;std::int16_t v;char side,valid;};
struct Response:Solver{
    using Solver::Solver;
    std::vector<int>rank,staticprice;
    std::vector<LineEntry>table;
    int mode=0;
    void init(int md,int lg){
        mode=md;table.assign(U(1)<<lg,{});
        for(int i=0;i<(int)x.size();++i)rank.push_back(pc(d[i]&primes));
        for(int i=0;i<(int)x.size();++i){
            int w=0;
            for(U s=u[i]&~bit(i);s;){int j=pop(s),den=(1<<rank[j])-1;w+=(65536+den/2)/den;}
            staticprice.push_back(w);
        }
    }
    int value(U m,int b,bool s){
        U mmx=0,mmn=0;
        for(U z=m;z;){
            int i=pop(z);U k=bit(i);bool lo=(d[i]&m)==k,hi=(u[i]&m)==k;
            if(lo&&hi){m^=k;++b;continue;}
            if(lo)mmn|=k;
            if(hi)mmx|=k;
        }
        if(!m)return(b+int(!s))/2;
        auto& slot=table[mix(m^mix((U(b)<<1)+s))&(table.size()-1)];
        if(slot.valid && slot.m==m && slot.b==b && slot.side==s)return slot.v;
        if(++visited>limit)throw Exhausted{};
        U opts=s?mmn:mmx;
        bool fixed=s?(mode!=0):(mode==0||mode==2);
        if(fixed){
            int idx=-1;std::int64_t high=-1;
            for(U z=opts;z;){
                int i=pop(z);std::int64_t key=0;
                if(!s){
                    U ds=d[i]&m;key=32*pc(ds);ds^=bit(i);
                    for(;ds;){int j=pop(ds),cnt=pc(u[j]&m)-1;key+=(cnt*cnt)>>(rank[j]-1);}
                }else if(mode==3){
                    key=(std::int64_t(rank[i]==1)<<40)+staticprice[i];
                }else{
                    for(U us=u[i]&m;us;){int j=pop(us),cnt=pc(d[j]&m);key+=(65536+cnt/2)/cnt;}
                }
                if(key>high || (key==high&&!s)){idx=i;high=key;}
            }
            opts=bit(idx);
        }
        int v=s?30000:-1;
        if(!fixed && b)v=(!s)+value(m,b-1,!s);
        for(;opts;){
            int i=pop(opts);
            if(s)v=std::min(v,value(m&~u[i],b,false));
            else v=std::max(v,pc(d[i]&m)+value(m&~d[i],b,true));
        }
        if(v<0||v>32760)throw std::logic_error("score outside representation");
        slot={m,b,(std::int16_t)v,char(s),1};return v;
    }
};
int main(int argc,char**argv){
    if(argc!=4)return 2;
    int lg=std::atoi(argv[1]);U cap=std::strtoull(argv[2],nullptr,10);
    int md=std::atoi(argv[3]);if(md<0||md>3)return 2;
    std::cout<<"n,B,mode,P,S,states\n";
    for(int n,B;std::cin>>n>>B;){
        try{
            Response g(n,B,0,1,cap);g.init(md,lg);
            int p=g.value(g.seed,g.bank,false),s=g.value(g.seed,g.bank,true);
            std::cout<<n<<','<<B<<','<<md<<','<<p<<','<<s<<','<<g.visited<<std::endl;
        }catch(Exhausted&){}
    }
}
