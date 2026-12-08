#include <map>

struct ProductGroup{std::vector<std::uint16_t>which;std::vector<int>g,p;};
struct ProductResidual{
    static constexpr int N=8192;
    static constexpr U SG=10000000;
    bool use;
    int nt;
    std::vector<ProductGroup>groups;
    std::vector<int>id;
    std::vector<std::uint32_t>price;
    ProductResidual(bool active,const std::vector<H>&f,const std::vector<H>&t,int lf,int lg,int lt):
        use(active),nt(t.size()),id(f.size()){
        std::map<U,int>uids;std::vector<U>us;
        for(std::size_t i=0;i<f.size();i++){
            U y=active&&int(i)<lf&&f[i].r<=2?f[i].u:UINT64_MAX;
            auto [p,ins]=uids.emplace(y,uids.size());id[i]=p->second;if(ins)us.push_back(y);
        }
        groups.resize(us.size());
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic)
#endif
        for(std::size_t j=0;j<us.size();j++){
            auto&g=groups[j];g.which.resize(lf);
            if(us[j]==UINT64_MAX){
                g.g.resize(lg);std::iota(g.g.begin(),g.g.end(),0);g.p.resize(lg,N+1);
                for(int h=0;h<lf;h++)g.which[h]=f[h].g;
            }else{
                std::map<std::pair<int,int>,int>ids;
                for(int h=0;h<lf;h++){
                    int k=W(N*4)*us[j]*f[h].u/(W(Q)*Q);assert(k<=N);
                    auto [p,ins]=ids.emplace(std::pair{f[h].g,k},ids.size());
                    assert(p->second<65536);g.which[h]=p->second;
                    if(ins){g.g.push_back(f[h].g);g.p.push_back(k);}
                }
            }
        }
        if(!active)return;
        price.resize(std::size_t(nt)*(N+2));
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic)
#endif
        for(int k=0;k<nt;k++){
            const auto&z=t[k];int zr=z.r<=2?z.r:1;
            for(int i=0;i<=N;i++){
                U sy=U(i)*Q/(4*N),sz=U(W(sy)*(z.r<=2?z.u:Q/2)/Q),w=S;
                Unseen un(z,sy,k>=lt||z.r>2);
                for(int c=0;c<(1<<zr);c++){
                    Opt op;op.insert(z,c,sy);op.order();
                    if(c)w=cp(w,op.get(false));
                    w=un.extra(w,op.get(true),op,sz);
                }
                price[std::size_t(k)*(N+2)+i]=up(w,S/SG);
            }
            price[std::size_t(k)*(N+2)+N+1]=SG;
        }
    }
};
