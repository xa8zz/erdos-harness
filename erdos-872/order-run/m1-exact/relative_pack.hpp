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
    static U change(U room,U k,U s){
        if(room==UINT64_MAX)return UINT64_MAX;
        if(room==k*Q)return room;
        if(room<k*s)return 0;
        if(s==Q)return UINT64_MAX;
        W q=W(room-k*s)*Q;
        return q>=W(UINT64_MAX)*(Q-s)?UINT64_MAX:up(q,Q-s);
    }
    static std::pair<U,U> future(const std::vector<std::pair<U,U>>&l,const H&y,int mask){
        if(!y.r)return {MAX,UINT64_MAX};
        U b=0,c=0;
        for(auto [ext,R]:l){
            if(R>=10000000ULL*Q)return {MAX,UINT64_MAX};
            if((mask&1)&&(!y.a[0]||R/y.a[0]>64))return {MAX,UINT64_MAX};
            U ub=mask&1?R/y.a[0]:0;
            for(U n=mask&1;n<=ub;n++){
                U R1=change(R,n,R>=n*Q?y.b[0]:y.a[0]),p=ext*std::max(U(1),n);
                if(y.r==1||!(mask&2)){
                    b=std::max(b,p);U fin=y.r==1?R1:change(R1,0,y.b[1]);
                    c=std::max(c,U(std::min(W(UINT64_MAX),W(p)*fin)));continue;
                }
                if(R1>=10000000ULL*Q||!y.a[1])return {MAX,UINT64_MAX};
                U k=R1/y.a[1];if(!k)continue;
                b=std::max(b,U(std::min(W(MAX),W(p)*k)));
                for(U s:{y.a[1],y.b[1]}){
                    if(R1<s)continue;
                    U m=std::max(U(1),R1/(2*s));
                    for(U z:{m,m+1})if(z*s<=R1){
                        U f=change(R1,z,s);
                        c=std::max(c,U(std::min(W(UINT64_MAX),W(p)*z*f)));
                    }
                }
            }
        }
        assert(b&&c);return {b,c};
    }
    static U price(const H&y,int r,const List&l,const H&ax){
        std::array<Opt,4>opts;std::array<U,4>need{};
        for(int b=0;b<(1<<y.r);b++){opts[b].insert(y,b,Q);opts[b].order();
            for(int j=0;j<opts[b].n;j++)need[b]+=opts[b].x[j];}
        U w=S;
        for(int a=0;a<(1<<r)-1;a++){
            U single=S,c0=0,inv=0;
            for(int b=0;b<(1<<y.r);b++){
                auto [p,c]=cap(l[a],opts[b],need[b]);
                auto [f,ec]=future(l[a],ax,b);p=std::min(p,f);
                if(a||b){
                    if(b&&!(b&(b-1))){single=cp(single,p);if(p<MAX)inv+=up(S,p);}
                    else w=cp(w,p);
                }
                if(!b){
                    c0=c;U z=single,iv=0;
                    if(c<UINT64_MAX&&y.u){z=up(W(single)*c,W(c)+y.u);iv=up(W(S)*y.u,c);}
                    if(ec<UINT64_MAX){z=std::min(z,up(W(single)*ec,W(ec)+Q));iv=std::max(iv,up(W(S)*Q,ec));}
                    single=z;inv+=iv;
                }else{
                    U z=w;if(c<UINT64_MAX&&y.u)z=up(W(w)*c,W(c)+y.u);
                    if(ec<UINT64_MAX)z=std::min(z,up(W(w)*ec,W(ec)+Q));
                    w=z;
                }
            }
            if(c0<UINT64_MAX){U tot=U(W(S)*Q/c0);
                if(tot>inv)single=up(W(single)*S*S,W(S)*S+W(tot-inv)*single);}
            w=up(W(w)*single,S);
        }
        return w;
    }
};
