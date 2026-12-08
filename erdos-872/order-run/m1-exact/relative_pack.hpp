#include <utility>
#ifdef _OPENMP
#include <omp.h>
#endif

struct Relative{
    std::array<U,4>lo{},hi{};
    using List=std::array<std::vector<std::pair<U,U>>,16>;
    void walk(const H&h,List&v,int j,int mask,U p,U room)const{
        if(j==h.r){
            if(mask==(1<<h.r)-1)return;
            auto&l=v[mask];for(auto [k,b]:l)if(k>=p&&b>=room)return;
            l.erase(std::remove_if(l.begin(),l.end(),[&](auto z){return p>=z.first&&room>=z.second;}),l.end());
            l.emplace_back(p,room);return;
        }
        assert(j>=0&&j<4&&lo[j]&&h.a[j]&&room<UINT64_MAX);
        U nmax=std::min(room/lo[j],Q/h.a[j]);
        for(U k=0;k<=nmax;k++){
            U x=room>=k*Q?hi[j]:lo[j];
            U nr=room==k*Q?room:x==Q?UINT64_MAX:up(W(room-k*x)*Q,Q-x);
            walk(h,v,j+1,mask|(k?1<<j:0),p*std::max(U(1),k),nr);
        }
    }
    static std::pair<U,U> cap(const std::vector<std::pair<U,U>>&l,Opt&z,U req){
        U b=0,c=0;
        for(auto [k,r]:l){
            if(r<req)continue;
            if(!z.n){b=std::max(b,k);c=std::max(c,U(std::min(W(UINT64_MAX),W(k)*r)));continue;}
            if(r>=10000000ULL*Q||!z.x[z.n-1])return {MAX,UINT64_MAX};
            b=std::max(b,U(std::min(W(MAX),W(k)*z.solve(0,r,false))));
            c=std::max(c,U(std::min(W(UINT64_MAX),W(k)*z.solve(0,r,true))));
        }
        assert(b&&c);return {b,c};
    }
    static U price(const H&y,int r,const List&l){
        std::array<Opt,4>opts;std::array<U,4>need{};
        for(int b=0;b<(1<<y.r);b++){opts[b].insert(y,b,Q);opts[b].order();
            for(int j=0;j<opts[b].n;j++)need[b]+=opts[b].x[j];}
        U w=S;
        for(int a=0;a<(1<<r)-1;a++){
            U single=S,c0=0,inv=0;
            for(int b=0;b<(1<<y.r);b++){
                auto [p,c]=cap(l[a],opts[b],need[b]);
                if(a||b){
                    if(b&&!(b&(b-1))){single=cp(single,p);if(p<MAX)inv+=up(S,p);}
                    else w=cp(w,p);
                }
                if(!b){
                    c0=c;if(c<UINT64_MAX&&y.u){single=up(W(single)*c,W(c)+y.u);inv+=up(W(S)*y.u,c);}
                }else if(c<UINT64_MAX&&y.u)w=up(W(w)*c,W(c)+y.u);
            }
            if(c0<UINT64_MAX){U tot=U(W(S)*Q/c0);
                if(tot>inv)single=up(W(single)*S*S,W(S)*S+W(tot-inv)*single);}
            w=up(W(w)*single,S);
        }
        return w;
    }
};
