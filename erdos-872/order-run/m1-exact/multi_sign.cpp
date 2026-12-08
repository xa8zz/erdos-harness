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
struct Cell{int c;I ul,uh,al,ah,bl,bh,cl=0,ch=0,m;};
struct Arg {int i; I v,p;};

int main(int argc,char**argv){
    if(argc!=6&&argc!=7)return 2;
    std::ifstream policy(argv[1]),input(argv[2]);int nb,gap,cp,cd,ca,nh=1;
    std::string first;std::getline(policy,first);std::istringstream hh(first);
    hh>>nb>>gap>>cp>>cd>>ca;if(!(hh>>nh))nh=1;
    int ct=0,cs=0,cb=0;hh>>ct>>cs>>cb;
    int base=cp+cd*ca,caa=base+ct*cs*cb,aa=std::max(1,gap)+1,ages=aa*nh,ns=ages*nb;
    std::vector<I>K(ns*caa),sum(ns),mass(caa);
    std::vector<int>to(ages*caa),row(ns);
    for(int s=0;s<ns;s++)row[s]=(s/nh/nb)*nh+(s/nh%nb)*nh/nb;
    for(int s=0;s<ns;s++)for(int j=0;j<caa;j++){policy>>K[s*caa+j];sum[s]+=K[s*caa+j];}
    for(int a=0;a<ages;a++)for(int j=0;j<caa;j++)
        to[a*caa+j]=(j<cp?std::min(aa-1,a/nh+1)*nb+j*nb/cp:
                     (j<base?(j-cp)/ca*nb/cd:(j-base)/(cs*cb)*nb/ct))*nh+a%nh;
    int nc;input>>nc;std::vector<Cell>cells(nc);
    for(auto&x:cells){input>>x.c>>x.ul>>x.uh>>x.al>>x.ah>>x.bl>>x.bh;
        if(ct)input>>x.cl>>x.ch;
        input>>x.m;mass[x.c]+=x.m;}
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
            acc[a*caa+x.c]+=W(x.m)*(x.ah+2*x.bh+4*x.ch+up(W(x.ch?8:x.bh?4:2)*x.uh*D[to[a*caa+x.c]],Q));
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
        if(outer&&argc==7){
            std::ifstream fine(argv[6]);int n;fine>>n;cells.resize(n);std::vector<I>m(caa);
            for(auto&x:cells){fine>>x.c>>x.ul>>x.uh>>x.al>>x.ah>>x.bl>>x.bh;
                if(ct)fine>>x.cl>>x.ch;
                fine>>x.m;m[x.c]+=x.m;}
            assert(m==mass);
        }
        for(auto&x:cells){
            int r=x.ch?3:(x.bh?2:1),m=1<<r;
            std::array<I,3>a{x.ah,x.bh,x.ch},al{x.al,x.bl,x.cl};I end[7]={};
            for(int mask=1;mask<m-(outer?1:0);mask++){
                I oth=0,mn=0;for(int j=0;j<r;j++)if((mask>>j)&1){oth+=a[j];mn=a[j];}
                W bud=(outer?0:W(Q)*Q)+W(v)*Q;
                I produ=I((bud-W(v)*(oth-mn))/(W(v)*mn));
                if((mask&(mask-1))!=0){
                    int last=0;while(!((mask>>last)&1))last++;
                    int first=last++;while(!((mask>>last)&1))last++;
                    int mid=-1;
                    if(mask==7){mid=last;last=2;}
                    int cnt=mid<0?2:3;
                    I ka=std::max(I(1),I(bud/(W(cnt)*v*a[first])));
                    I kb=mid<0?1:std::max(I(1),I(bud/(W(cnt)*v*a[mid])));
                    for(I ka1:{I(1),ka,ka+1})for(I kb1:{I(1),kb,kb+1}){
                        if(mid<0&&kb1!=1)continue;
                        W rem=bud-W(v)*(ka1*a[first]+(mid<0?0:kb1*a[mid]));
                        if(rem>0)produ=std::max(produ,ka1*kb1*I(rem/(W(v)*a[last])));
                    }
                }
                assert(produ>0);
                for(int b=0;b<=B;b++)end[b]+=loss(b,produ);
            }
            std::array<std::array<I,7>,12> sums{};assert(ages<=12);
            for(int aa0=0;aa0<ages;aa0++)for(int b=0;b<=B;b++)sums[aa0][b]=end[b];
            for(int mask=0;mask<m-(outer?1:0);mask++){
                I om=0;for(int z=0;z<r;z++)if(!((mask>>z)&1))om+=al[z];
                W den0=(outer?0:W(Q)*Q)+W(v)*om;
                std::array<Arg,40>opts{};int no=0;
                auto put=[&](I ka,I kb,I kc){
                    I kp=ka*kb*kc;W den=den0-W(v)*((ka-1)*a[0]+(kb-1)*a[1]+(kc-1)*a[2]);if(den<=0)return;
                    if(kp!=1&&W(x.uh)*v>den)return;
                    I y=up(W(Q)*x.uh*v,den);
                    if(kp==1)y=std::min(y,outer?Q:(v+1)/2);
                    if(y>Q||(!outer&&y>=v))return;
                    int p= y<grid.front()?-1:int(std::lower_bound(grid.begin(),grid.end(),y)-grid.begin());
                    if(p>=i)return;
                    for(int j=0;j<no;j++)if(opts[j].p==kp&&opts[j].v<=y)return;
                    assert(no<int(opts.size()));
                    opts[no++]={p,y,kp};
                };
                put(1,1,1);
                for(int mask2=mask;mask2>0;mask2=(mask2-1)&mask){
                    W avail=den0;
                    int cnt=1;for(int z=0;z<r;z++)if((mask2>>z)&1){avail+=W(v)*a[z];cnt++;}
                    I ka=(mask2&1)?std::max(I(1),I(avail/(W(v)*cnt*a[0]))):1;
                    I kb=(mask2&2)?std::max(I(1),I(avail/(W(v)*cnt*a[1]))):1;
                    I kc=(mask2&4)?std::max(I(1),I(avail/(W(v)*cnt*a[2]))):1;
                    for(int ea=0;ea<=bool(mask2&1);ea++)for(int eb=0;eb<=bool(mask2&2);eb++)
                        for(int ec=0;ec<=bool(mask2&4);ec++)put(ka+ea,kb+eb,kc+ec);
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
