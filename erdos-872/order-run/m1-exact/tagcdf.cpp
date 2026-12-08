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
struct Cell{int c;I ul,uh,al,ah,bl,bh,cl=0,ch=0,dl=0,dh=0,m;};
struct Arg {int i; I v,p;};
#include "tag_cdf.hpp"

int main(int argc,char**argv){
    if(argc!=9)return 2;
    std::ifstream policy(argv[1]),input(argv[2]);int nb,gap,cp,cd,ca,nh=1;
    std::string first;std::getline(policy,first);std::istringstream hh(first);
    hh>>nb>>gap>>cp>>cd>>ca;if(!(hh>>nh))nh=1;
    int ct=0,cs=0,cb=0,c4=0,k4=0;hh>>ct>>cs>>cb>>c4>>k4;assert(c4>0&&k4>0);
    int base=cp+cd*ca,b4=base+ct*cs*cb,caa=b4+c4*k4,aa=std::max(1,gap)+1,ages=aa*nh,ns=ages*nb;
    std::vector<I>K(ns*caa),sum(ns),mass(caa);
    std::vector<int>to(ages*caa),row(ns);
    for(int s=0;s<ns;s++)row[s]=(s/nh/nb)*nh+(s/nh%nb)*nh/nb;
    for(int s=0;s<ns;s++)for(int j=0;j<caa;j++){policy>>K[s*caa+j];sum[s]+=K[s*caa+j];}
    for(int a=0;a<ages;a++)for(int j=0;j<caa;j++)
        to[a*caa+j]=(j<cp?std::min(aa-1,a/nh+1)*nb+j*nb/cp:
                     (j<base?(j-cp)/ca*nb/cd:j<b4?(j-base)/(cs*cb)*nb/ct:(j-b4)/k4*nb/c4))*nh+a%nh;
    int nc;input>>nc;std::vector<Cell>cells(nc);
    for(auto&x:cells){input>>x.c>>x.ul>>x.uh>>x.al>>x.ah>>x.bl>>x.bh;
        input>>x.cl>>x.ch>>x.dl>>x.dh;
        input>>x.m;mass[x.c]+=x.m;}
    for(auto v:mass)assert(v>0);
    int sub=std::atoi(argv[3]),bands=std::atoi(argv[4]),B=std::atoi(argv[5]);
    assert(sub>0&&bands>0&&bands<=10&&B>=1&&B<=6);
    std::vector<I>grid;
    for(int j=bands-1;j>=0;j--)for(int k=0;k<sub;k++)grid.push_back(up(W(Q)*(sub+k),W(sub)*(I(1)<<(j+1))));
    grid.push_back(Q);int nv=grid.size();
    std::vector<I>F(nv*ns*(B+1)),D(ns,4*Q),dd(ns),L(100001);
    std::vector<W>acc(ages*caa*(B+1));
    for(int it=0;it<60;it++){
        std::fill(acc.begin(),acc.end(),0);
        for(auto&x:cells)for(int a=0;a<ages;a++)
            acc[a*caa+x.c]+=W(x.m)*(x.ah+2*x.bh+4*x.ch+8*x.dh+up(W(x.dh?16:x.ch?8:x.bh?4:2)*x.uh*D[to[a*caa+x.c]],Q));
        for(int s=0;s<ns;s++){
            W w=0;for(int j=0;j<caa;j++)w+=W(K[s*caa+j])*up(acc[row[s]*caa+j],mass[j]);
            dd[s]=up(w,sum[s]);assert(dd[s]<=D[s]);
        }
        dd.swap(D);
    }
    std::vector<I>D2(ns,4*Q);
    for(int it=0;it<40;it++){
        std::fill(acc.begin(),acc.end(),0);
        for(auto&x:cells){
            int r=x.dh?4:x.ch?3:x.bh?2:1;std::array<I,4>a{x.ah,x.bh,x.ch,x.dh};
            I base2=0;
            for(int mask=1;mask<(1<<r);mask++){
                I m=0,n=0;for(int j=0;j<r;j++)if((mask>>j)&1){n=m;m=a[j];}
                base2+=up(W(m)*(n+x.uh),Q);
            }
            for(int h=0;h<ages;h++)acc[h*caa+x.c]+=W(x.m)*(base2+up(W(1<<r)*x.uh*x.uh*D2[to[h*caa+x.c]],W(Q)*Q));
        }
        for(int s=0;s<ns;s++){
            W y=0;for(int j=0;j<caa;j++)y+=W(K[s*caa+j])*up(acc[row[s]*caa+j],mass[j]);
            dd[s]=up(y,sum[s]);assert(dd[s]<=D2[s]);
        }
        dd.swap(D2);
    }
    for(I k=1;k<I(L.size());k++){
        I a=up(Q,2*k+1),p=a,tot=0;
        for(int e=1;e<25;e+=2){tot+=up(W(2)*p,e);p=up(W(p)*a*a,W(Q)*Q);}
        L[k]=tot+up(W(3)*p,25);
    }
    auto loss=[&](I b,I k){return !b?up(Q,k):(b*k<I(L.size())?L[b*k]:up(Q,b*k));};
    int T=std::atoi(argv[7]),cut=std::atoi(argv[8]);assert(T>=64&&cut>=8&&cut<=256&&2*T>cut+1);
    std::ifstream fine(argv[6]);int n0;fine>>n0;std::vector<Cell>finecells(n0);std::vector<I>cm(caa);
    for(auto&x:finecells){fine>>x.c>>x.ul>>x.uh>>x.al>>x.ah>>x.bl>>x.bh>>x.cl>>x.ch>>x.dl>>x.dh>>x.m;cm[x.c]+=x.m;}
    assert(cm==mass);
    Intensity intensity(T,ns,finecells,caa,ages,mass,K,sum,row,to);
    std::vector<I>delta((B+1)*(cut+1));
    for(int b=0;b<=B;b++)for(int j=1;j<=cut;j++)
        delta[b*(cut+1)+j]=j==cut?loss(b,j):b?loss(1,I(j)*(b*(j+1)+1)):up(Q,I(j)*(j+1));
    auto val=[&](Arg p,int n,int b){
        I bank=b?b*p.p:0,den=bank>B?bank:(b?1:p.p);
        int h=bank>B?0:bank;
        I z=p.i<0?up(W(D[n]-Q)*p.v,W(Q)*std::max(1,h)):F[(p.i*ns+n)*(B+1)+h];
        z=std::min(z,up(W(4)*D2[n]*p.v*p.v,W(Q)*Q*std::max(1,h)));
        return den==1?z:up(z,den);
    };
    for(int i=0;i<=nv;i++){
        bool outer=i==nv;I v=outer?Q:grid[i];
        std::fill(acc.begin(),acc.end(),0);
        if(outer)cells.swap(finecells);
        for(auto&x:cells){
            int r=x.dh?4:x.ch?3:(x.bh?2:1),m=1<<r;
            std::array<I,4>a{x.ah,x.bh,x.ch,x.dh},al{x.al,x.bl,x.cl,x.dl};I end[7]={};
            for(int mask=1;mask<m-(outer?1:0);mask++){
                if(!outer&&!(mask&(mask-1)))continue;
                I oth=0,mn=0;for(int j=0;j<r;j++)if((mask>>j)&1){oth+=a[j];mn=a[j];}
                W bud=(outer?0:W(Q)*Q)+W(v)*Q;
                I produ=std::max(I(1),I((bud-W(v)*(oth-mn))/(W(v)*mn)));
                if(r==4&&(mask&(mask-1))!=0){
                    for(int sel=mask;sel;sel=(sel-1)&mask){
                        I fixed=0;int cnt=0,last=0;
                        for(int z=0;z<4;z++)if((mask>>z)&1){
                            if((sel>>z)&1){cnt++;last=z;}else fixed+=a[z];}
                        if(cnt<2||bud<=W(v)*fixed)continue;
                        I take=fixed,pack=1;
                        for(int z=0;z<last;z++)if((sel>>z)&1){
                            I k=std::max(I(1),I((bud-W(v)*fixed)/(W(v)*cnt*a[z])));
                            take+=k*a[z];pack*=k;
                        }
                        if(bud>W(v)*take)produ=std::max(produ,pack*I((bud-W(v)*take)/(W(v)*a[last])));
                    }
                }
                else if((mask&(mask-1))!=0){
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
                std::array<Arg,90>opts{};int no=0;
                std::array<std::pair<I,I>,112>tags{};int nt=0;
                auto put=[&](I ka,I kb,I kc,I kd){
                    I kp=ka*kb*kc*kd;W den=den0-W(v)*((ka-1)*a[0]+(kb-1)*a[1]+(kc-1)*a[2]+(kd-1)*a[3]);
                    if(outer||mask){
                        W z=den>=0?W(Q)+W(Q)*den/(W(v)*x.uh):
                            (x.ul?W(Q)-(-W(Q)*den+W(v)*x.ul-1)/(W(v)*x.ul):0);
                        if(kp==1)z=std::max(z,outer?W(2)*Q:W(Q)+W(2)*Q*Q/v);
                        if(z>0){
                            I cap=I(std::min(z,W(Q)*10000000));int t0=0;
                            for(;t0<nt;t0++)if(tags[t0].first==kp){tags[t0].second=std::max(tags[t0].second,cap);break;}
                            if(t0==nt){assert(nt<int(tags.size()));tags[nt++]={kp,cap};}
                        }
                    }
                    if(den<=0)return;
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
                put(1,1,1,1);
                if(mask&&!(mask&(mask-1)))for(int k=2;k<=12;k++)put((mask&1)?k:1,(mask&2)?k:1,(mask&4)?k:1,(mask&8)?k:1);
                for(int mask2=mask;mask2>0;mask2=(mask2-1)&mask){
                    if(r==4&&mask2!=mask&&(mask2&(mask2-1)))continue;
                    W avail=den0;
                    int cnt=1;for(int z=0;z<r;z++)if((mask2>>z)&1){avail+=W(v)*a[z];cnt++;}
                    I ka=(mask2&1)?std::max(I(1),I(avail/(W(v)*cnt*a[0]))):1;
                    I kb=(mask2&2)?std::max(I(1),I(avail/(W(v)*cnt*a[1]))):1;
                    I kc=(mask2&4)?std::max(I(1),I(avail/(W(v)*cnt*a[2]))):1;
                    I kd=(mask2&8)?std::max(I(1),I(avail/(W(v)*cnt*a[3]))):1;
                    for(int ea=0;ea<=bool(mask2&1);ea++)for(int eb=0;eb<=bool(mask2&2);eb++)
                        for(int ec=0;ec<=bool(mask2&4);ec++)for(int ed=0;ed<=bool(mask2&8);ed++)put(ka+ea,kb+eb,kc+ec,kd+ed);
                }
                assert(no>0);
                W smooth=1,tailden=1;int mi=T,lo=cut+1;
                std::array<int,257> idx{};
                if(nt){
                    I minb=0;
                    for(int t=0;t<nt;t++){
                        auto [p,cap]=tags[t];
                        smooth=std::max(smooth,W(p)*(cap-Q));
                        minb=std::max<I>(minb,std::min<W>(cut+1,W(p)*(cap/Q)));
                    }
                    lo=int(std::max<I>(1,minb));
                    if(lo<=cut){
                        for(int m0=lo;m0<=cut;m0++){I z=0;
                            for(int t=0;t<nt;t++)z=std::max(z,tags[t].second/(m0/tags[t].first+1));
                            idx[m0]=std::min<I>(T,W(z)*T/Q);assert(idx[m0]>0);
                        }
                        I tu=0;for(int t=0;t<nt;t++)tu=std::max(tu,up(tags[t].second,cut/tags[t].first+1));
                        tu=std::min(Q,tu);mi=up(W(tu)*T,Q);
                        for(int t=0;t<nt;t++)tailden=std::max(tailden,W(tags[t].first)*(tags[t].second-tu));
                    }
                }
                for(int aa0=0;aa0<ages;aa0++){
                    int n=to[aa0*caa+x.c];
                    for(int b=0;b<=B;b++){
                        I best=val(opts[0],n,b);
                        for(int t=1;t<no;t++)best=std::min(best,val(opts[t],n,b));
                        if(nt){
                            I cb0=std::max(1,b);
                            I val0=up(W(Q)*Q,smooth*cb0);
                            if(lo<=cut){
                                W xsum=0;
                                for(int m0=lo;m0<=cut;m0++)xsum+=W(delta[b*(cut+1)+m0])*intensity.cnt[idx[m0]*ns+n];
                                val0=std::min(val0,up(xsum,Q)+up(W(Q)*intensity.tag[mi*ns+n],tailden*cb0));
                            }
                            best+=val0;
                        }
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
            F[(i*ns+s)*(B+1)+b]=std::min({up(w,sum[s]),up(W(v)*(D[s]-Q),W(Q)*std::max(1,b)),
                up(W(4)*D2[s]*v*v,W(Q)*Q*std::max(1,b))});
        }
    }
    for(auto a:mass)std::cout<<a<<" ";
    std::cout<<"\n";
    for(int a=0;a<ages;a++){for(int j=0;j<caa;j++)std::cout<<up(acc[(a*caa+j)*(B+1)+1],mass[j])<<" ";std::cout<<"\n";}
}
