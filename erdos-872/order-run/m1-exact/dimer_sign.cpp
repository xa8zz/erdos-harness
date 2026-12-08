#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <vector>

using I=std::int64_t;
using W=__int128_t;
constexpr I Q=1000000000;
I up(W a,W b){return I((a+b-1)/b);}
struct Cell{int c;I ul,uh,al,ah,bl,bh,m;};
struct Loc{int i;I v;};

int main(int argc,char**argv){
    if(argc!=5)return 2;
    std::ifstream policy(argv[1]),input(argv[2]);int nb,gap,cp,cd,ca,nh=1;
    std::string first;std::getline(policy,first);std::istringstream hh(first);
    hh>>nb>>gap>>cp>>cd>>ca;if(!(hh>>nh))nh=1;
    int caa=cp+cd*ca,aa=std::max(1,gap)+1,ages=aa*nh,ns=ages*nb;
    std::vector<I> K(ns*caa),sum(ns),mass(caa);
    std::vector<int> to(ages*caa),row(ns);
    for(int s=0;s<ns;s++)row[s]=(s/nh/nb)*nh+(s/nh%nb)*nh/nb;
    for(int s=0;s<ns;s++)for(int j=0;j<caa;j++){policy>>K[s*caa+j];sum[s]+=K[s*caa+j];}
    for(int a=0;a<ages;a++)for(int j=0;j<caa;j++){
        int n=j<cp?std::min(aa-1,a/nh+1)*nb+j*nb/cp:(j-cp)/ca*nb/cd;
        to[a*caa+j]=n*nh+a%nh;
    }
    int nc;input>>nc;std::vector<Cell> cells(nc);
    for(auto& x:cells){input>>x.c>>x.ul>>x.uh>>x.al>>x.ah>>x.bl>>x.bh>>x.m;mass[x.c]+=x.m;}
    for(I a:mass)assert(a>0);
    int sub=std::atoi(argv[3]),bands=std::atoi(argv[4]);
    assert(sub>0&&bands>1&&bands<24);
    std::vector<I> grid;
    for(int j=bands-1;j>=0;j--)for(int k=0;k<sub;k++)grid.push_back(up(W(Q)*(sub+k),W(sub)*(I(1)<<(j+1))));
    grid.push_back(Q);int nv=grid.size();
    std::vector<I> F(nv*ns),D(ns,4*Q),dd(ns);
    std::vector<W> accum(ages*caa);
    for(int it=0;it<60;it++){
        std::fill(accum.begin(),accum.end(),0);
        for(auto& x:cells)for(int a=0;a<ages;a++){
            I l=x.ah+2*x.bh,k=x.bh?4:2;
            accum[a*caa+x.c]+=W(x.m)*(l+up(W(k)*x.uh*D[to[a*caa+x.c]],Q));
        }
        for(int s=0;s<ns;s++){
            W n=0;for(int j=0;j<caa;j++)n+=W(K[s*caa+j])*up(accum[row[s]*caa+j],mass[j]);
            dd[s]=up(n,sum[s]);assert(dd[s]<=D[s]);
        }
        dd.swap(D);
    }
    auto loc=[&](I v){
        v=std::min(v,Q);if(v<grid.front())return Loc{-1,v};
        return Loc{int(std::lower_bound(grid.begin(),grid.end(),v)-grid.begin()),v};
    };
    auto get=[&](Loc l,int n){return l.i<0?up(W(D[n])*l.v,Q):F[l.i*ns+n];};
    std::vector<I> L(10001);
    for(I k=1;k<I(L.size());k++){
        I a=up(Q,2*k+1),p=a,tot=0;
        for(int e=1;e<25;e+=2){tot+=up(W(2)*p,e);p=up(W(p)*a*a,W(Q)*Q);}
        L[k]=tot+up(W(3)*p,25);
    }
    auto logcost=[&](I k){assert(k>0);return k<I(L.size())?L[k]:up(Q,k);};
    auto cap=[&](I v,I oth,I z){return I((W(Q-oth)*v+W(Q)*Q)/(W(v)*z));};
    for(int i=0;i<nv;i++){
        I v=grid[i];std::fill(accum.begin(),accum.end(),0);
        for(auto& x:cells){
            I cost=logcost(cap(v,0,x.ah));bool pair=x.bh>0;
            if(pair)cost+=logcost(cap(v,0,x.bh))+logcost(cap(v,x.ah,x.bh));
            std::array<I,4> missing{Q-x.uh,pair?x.bl:0,x.al,0};
            std::array<Loc,4> pts{};int lim=pair?4:2;
            for(int j=0;j<lim;j++){
                I y=up(W(Q)*x.uh*v,W(Q)*Q+W(v)*missing[j]);
                pts[j]=loc(y);assert(pts[j].i<i);
            }
            for(int a=0;a<ages;a++){
                int n=to[a*caa+x.c];I l=cost;
                for(int j=0;j<lim;j++)l+=get(pts[j],n);
                accum[a*caa+x.c]+=W(x.m)*l;
            }
        }
        for(int s=0;s<ns;s++){
            W w=0;for(int j=0;j<caa;j++)w+=W(K[s*caa+j])*up(accum[row[s]*caa+j],mass[j]);
            F[i*ns+s]=std::min(up(w,sum[s]),up(W(v)*D[s],Q));
        }
    }
    std::fill(accum.begin(),accum.end(),0);
    for(auto& x:cells){
        bool pair=x.bh>0;I l=pair?logcost(Q/x.ah)+logcost(Q/x.bh):0;
        auto e=loc(up(W(Q)*x.uh,Q-x.uh));Loc p{},q{};
        if(pair){p=loc(up(W(Q)*x.uh,x.al));q=loc(up(W(Q)*x.uh,x.bl));}
        for(int a=0;a<ages;a++){
            int n=to[a*caa+x.c];I loss=l+get(e,n)+(pair?get(p,n)+get(q,n):0);
            accum[a*caa+x.c]+=W(x.m)*loss;
        }
    }
    for(int j=0;j<caa;j++)std::cout<<mass[j]<<" ";
    std::cout<<"\n";
    for(int a=0;a<ages;a++){for(int j=0;j<caa;j++)std::cout<<up(accum[a*caa+j],mass[j])<<" ";std::cout<<"\n";}
}
