#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <vector>

using I=std::int64_t;
using W=__int128_t;
constexpr I Q=1000000000;
I up(W a,W b){assert(a>=0&&b>0);return I((a+b-1)/b);}
struct Cell{int c;I ul,uh,al,ah,bl,bh,m;};
struct Arg {int i; I v,p;};

int main(int argc,char**argv){
    if(argc!=6)return 2;
    std::ifstream policy(argv[1]),input(argv[2]);int nb,gap,cp,cd,ca,nh=1;
    std::string first;std::getline(policy,first);std::istringstream hh(first);
    hh>>nb>>gap>>cp>>cd>>ca;if(!(hh>>nh))nh=1;
    int caa=cp+cd*ca,aa=std::max(1,gap)+1,ages=aa*nh,ns=ages*nb;
    std::vector<I>K(ns*caa),sum(ns),mass(caa);
    std::vector<int>to(ages*caa),row(ns);
    for(int s=0;s<ns;s++)row[s]=(s/nh/nb)*nh+(s/nh%nb)*nh/nb;
    for(int s=0;s<ns;s++)for(int j=0;j<caa;j++){policy>>K[s*caa+j];sum[s]+=K[s*caa+j];}
    for(int a=0;a<ages;a++)for(int j=0;j<caa;j++)
        to[a*caa+j]=(j<cp?std::min(aa-1,a/nh+1)*nb+j*nb/cp:(j-cp)/ca*nb/cd)*nh+a%nh;
    int nc;input>>nc;std::vector<Cell>cells(nc);
    for(auto&x:cells){input>>x.c>>x.ul>>x.uh>>x.al>>x.ah>>x.bl>>x.bh>>x.m;mass[x.c]+=x.m;}
    for(auto v:mass)assert(v>0);
    int sub=std::atoi(argv[3]),bands=std::atoi(argv[4]),B=std::atoi(argv[5]);
    assert(sub>0&&bands>0&&bands<16&&B>=1&&B<=6);
    std::vector<I>grid;
    for(int j=bands-1;j>=0;j--)for(int k=0;k<sub;k++)grid.push_back(up(W(Q)*(sub+k),W(sub)*(I(1)<<(j+1))));
    grid.push_back(Q);int nv=grid.size();
    std::vector<I>F(nv*ns*(B+1)),D(ns,4*Q),dd(ns),L(100001);
    std::vector<W>acc(ages*caa*(B+1));
    for(int it=0;it<60;it++){
        std::fill(acc.begin(),acc.end(),0);
        for(auto&x:cells)for(int a=0;a<ages;a++)
            acc[a*caa+x.c]+=W(x.m)*(x.ah+2*x.bh+up(W(x.bh?4:2)*x.uh*D[to[a*caa+x.c]],Q));
        for(int s=0;s<ns;s++){
            W w=0;for(int j=0;j<caa;j++)w+=W(K[s*caa+j])*up(acc[row[s]*caa+j],mass[j]);
            dd[s]=up(w,sum[s]);assert(dd[s]<=D[s]);
        }
        dd.swap(D);
    }
    for(I k=1;k<I(L.size());k++){
        I a=up(Q,2*k+1),p=a,tot=0;
        for(int e=1;e<25;e+=2){tot+=up(W(2)*p,e);p=up(W(p)*a*a,W(Q)*Q);}
        L[k]=tot+up(W(3)*p,25);
    }
    auto loss=[&](I b,I k){return !b?up(Q,k):(b*k<I(L.size())?L[b*k]:up(Q,b*k));};
    auto val=[&](Arg p,int n,int b){
        I bank=b?b*p.p:0,den=bank>B?bank:(b?1:p.p);
        int h=bank>B?0:bank;
        I z=p.i<0?up(W(D[n])*p.v,W(Q)*std::max(1,h)):F[(p.i*ns+n)*(B+1)+h];
        return den==1?z:up(z,den);
    };
    for(int i=0;i<=nv;i++){
        bool outer=i==nv;I v=outer?Q:grid[i];
        std::fill(acc.begin(),acc.end(),0);
        for(auto&x:cells){
            int m=x.bh?4:2;
            std::array<I,2>a{x.ah,x.bh},al{x.al,x.bl};I end[7]={};
            for(int mask=1;mask<m-(outer?1:0);mask++){
                I oth=((mask&1)?a[0]:0)+((mask&2)?a[1]:0),mn=(mask&2)?a[1]:a[0];
                W bud=(outer?0:W(Q)*Q)+W(v)*Q;
                I produ=I((bud-W(v)*(oth-mn))/(W(v)*mn));
                if(mask==3){
                    I z=std::max(I(1),I(bud/(W(2)*v*a[0])));
                    for(I k: {z,z+1})if(bud>W(v)*k*a[0])produ=std::max(produ,k*I((bud-W(v)*k*a[0])/(W(v)*a[1])));
                }
                assert(produ>0);
                for(int b=0;b<=B;b++)end[b]+=loss(b,produ);
            }
            std::array<std::array<I,7>,12> sums{};assert(ages<=12);
            for(int aa0=0;aa0<ages;aa0++)for(int b=0;b<=B;b++)sums[aa0][b]=end[b];
            for(int mask=0;mask<m-(outer?1:0);mask++){
                I om=0;for(int z=0;z<(m==4?2:1);z++)if(!((mask>>z)&1))om+=al[z];
                W den0=(outer?0:W(Q)*Q)+W(v)*om;
                std::array<Arg,24>opts{};int no=0;
                auto put=[&](I ka,I kb){
                    W den=den0-W(v)*((ka-1)*a[0]+(kb-1)*a[1]);if(den<=0)return;
                    if((ka!=1||kb!=1)&&W(x.uh)*v>den)return;
                    I y=up(W(Q)*x.uh*v,den);
                    if(ka==1&&kb==1)y=std::min(y,outer?Q:(v+1)/2);
                    if(y>Q||(!outer&&y>=v))return;
                    int p= y<grid.front()?-1:int(std::lower_bound(grid.begin(),grid.end(),y)-grid.begin());
                    if(p>=i)return;
                    for(int j=0;j<no;j++)if(opts[j].p==ka*kb&&opts[j].v<=y)return;
                    assert(no<int(opts.size()));
                    opts[no++]={p,y,ka*kb};
                };
                put(1,1);
                for(int mask2=mask;mask2>0;mask2=(mask2-1)&mask){
                    W avail=den0;
                    for(int z=0;z<2;z++)if((mask2>>z)&1)avail+=W(v)*a[z];
                    int cnt=(mask2==3?3:2);
                    I ka=(mask2&1)?std::max(I(1),I(avail/(W(v)*cnt*a[0]))):1;
                    I kb=(mask2&2)?std::max(I(1),I(avail/(W(v)*cnt*a[1]))):1;
                    for(int ea=0;ea<=bool(mask2&1);ea++)for(int eb=0;eb<=bool(mask2&2);eb++)put(ka+ea,kb+eb);
                }
                assert(no>0);
                for(int aa0=0;aa0<ages;aa0++){
                    int n=to[aa0*caa+x.c];
                    for(int b=0;b<=B;b++){
                        I best=val(opts[0],n,b);
                        for(int t=1;t<no;t++)best=std::min(best,val(opts[t],n,b));
                        sums[aa0][b]+=best;
                    }
                }
            }
            for(int aa0=0;aa0<ages;aa0++)for(int b=0;b<=B;b++)
                acc[(aa0*caa+x.c)*(B+1)+b]+=W(x.m)*sums[aa0][b];
        }
        if(outer)break;
        for(int s=0;s<ns;s++)for(int b=0;b<=B;b++){
            W w=0;for(int j=0;j<caa;j++)w+=W(K[s*caa+j])*up(acc[(row[s]*caa+j)*(B+1)+b],mass[j]);
            F[(i*ns+s)*(B+1)+b]=std::min(up(w,sum[s]),up(W(v)*D[s],W(Q)*std::max(1,b)));
        }
    }
    for(auto a:mass)std::cout<<a<<" ";
    std::cout<<"\n";
    for(int a=0;a<ages;a++){for(int j=0;j<caa;j++)std::cout<<up(acc[(a*caa+j)*(B+1)+1],mass[j])<<" ";std::cout<<"\n";}
}
