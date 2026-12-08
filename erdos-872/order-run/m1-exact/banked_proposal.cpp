#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>

struct Root{int r=0;double u=0,m=0;std::array<double,3>a{};};
struct Op{int z;double frac,p;};
struct Term{double end[3]{};std::array<std::vector<Op>,8>op;int n;};

int main(int argc,char**argv){
    if(argc!=7)return 2;
    std::ifstream pol(argv[1]),cells(argv[2]);int nb,gap,cp,cd,ca,nh,ct,cs,cb;
    pol>>nb>>gap>>cp>>cd>>ca>>nh>>ct>>cs>>cb;
    int nv=std::atoi(argv[3]),steps=std::atoi(argv[4]);double eta=std::atof(argv[5]);
    int base=cp+cd*ca,nc=base+ct*cs*cb,age=std::max(1,gap)+1,na=age*nh,ns=na*nb;
    std::vector<int>to(na*nc),row(ns);
    for(int a=0;a<na;a++)for(int j=0;j<nc;j++)
        to[a*nc+j]=(j<cp?std::min(age-1,a/nh+1)*nb+j*nb/cp:
                    (j<base?(j-cp)/ca*nb/cd:(j-base)/(cs*cb)*nb/ct))*nh+a%nh;
    for(int s=0;s<ns;s++)row[s]=(s/nh/nb)*nh+(s/nh%nb)*nh/nb;
    std::vector<double>P(ns*nc),mass(nc);std::vector<Root>rs(nc);
    for(int s=0;s<ns;s++){double sum=0;for(int j=0;j<nc;j++){pol>>P[s*nc+j];sum+=P[s*nc+j];}
        for(int j=0;j<nc;j++)P[s*nc+j]/=sum;}
    int nn;cells>>nn;
    for(int i=0;i<nn;i++){
        int j;double ul,uh,al,ah,bl,bh,cl,ch,m;
        cells>>j>>ul>>uh>>al>>ah>>bl>>bh>>cl>>ch>>m;
        auto &r=rs[j];r.r=ch?3:(bh?2:1);r.m+=m;
        r.u+=m*(ul+uh)/2e9;r.a[0]+=m*(al+ah)/2e9;r.a[1]+=m*(bl+bh)/2e9;r.a[2]+=m*(cl+ch)/2e9;
    }
    for(int j=0;j<nc;j++){auto&r=rs[j];r.u/=r.m;for(auto&x:r.a)x/=r.m;
        r.a[r.r-1]=1-r.u;for(int k=0;k<r.r-1;k++)r.a[r.r-1]-=r.a[k];mass[j]=r.m/1e16;}
    std::vector<Term>term((nv+2)*nc);
    for(int i=1;i<=nv+1;i++)for(int j=0;j<nc;j++){
        bool outer=i>nv;auto&r=rs[j];auto&t=term[i*nc+j];int m=1<<r.r;
        double v=double(i)/nv,cap=outer?1:1+1/v;
        t.n=m-outer;
        for(int mask=0;mask<t.n;mask++){
            double total=0,mn=0;for(int k=0;k<r.r;k++)if((mask>>k)&1){total+=r.a[k];mn=r.a[k];}
            double maxp=mask?std::floor((cap-total+mn)/mn+1.e-10):1;
            for(int a=0;a<2;a++)for(int sel=mask;;sel=(sel-1)&mask){
                double avail=cap-(a?r.u:0)-total;int d=a;
                for(int k=0;k<r.r;k++)if((sel>>k)&1){avail+=r.a[k];d++;}
                if(d){
                    std::array<double,3>n{1,1,1};
                    for(int k=0;k<r.r;k++)if((sel>>k)&1)n[k]=std::max(1.,std::floor(avail/(d*r.a[k])));
                    for(int add=sel;;add=(add-1)&sel){
                        double p=1,take=0;
                        for(int k=0;k<r.r;k++)if((mask>>k)&1){double z=n[k]+((add>>k)&1);p*=z;take+=z*r.a[k];}
                        if(!a){if(take<=cap+1.e-12)maxp=std::max(maxp,p);}
                        else if(cap-take>r.u){
                            double y=nv*r.u/(cap-take-r.u);
                            if(y<nv+1.e-8&&(y<i-1||outer)){
                                y=std::min(double(nv),y);int z=std::min(nv-1,int(y));bool fresh=true;
                                for(auto&o:t.op[mask])if(o.p==p&&o.z+o.frac<=y+1.e-10)fresh=false;
                                if(fresh)t.op[mask].push_back({z,y-z,p});
                            }
                        }
                        if(!add)break;
                    }
                }
                if(!sel)break;
            }
            if(t.op[mask].empty())t.op[mask].push_back({0,std::min(.999999,r.u*v*nv/(cap-v+1)),1});
            if(mask)for(int b=0;b<3;b++)t.end[b]+=b?std::log1p(1/(b*maxp)):1/maxp;
        }
    }
    int dz=(nv+2)*na*nc*3;
    std::vector<double>C(dz),F((nv+1)*ns*3),adj(F.size()),T(ns*ns),pi(ns),h(ns),tmp(ns),rw(ns),der(ns*nc);
    std::vector<unsigned char>pick(std::size_t(dz)*8);
    auto kf=[&](int z,int n,int b){return(z*ns+n)*3+b;};
    auto kc=[&](int i,int a,int j,int b){return((i*na+a)*nc+j)*3+b;};
    auto evaluate=[&](Op o,int n,int b){double bank=b*o.p;int h=bank>2?0:int(bank);
        return ((1-o.frac)*F[kf(o.z,n,h)]+o.frac*F[kf(o.z+1,n,h)])/(b?(bank>2?bank:1):o.p);};
    auto push=[&](Op o,int n,int b,double am){double bank=b*o.p;int h=bank>2?0:int(bank);
        am/=b?(bank>2?bank:1):o.p;adj[kf(o.z,n,h)]+=(1-o.frac)*am;adj[kf(o.z+1,n,h)]+=o.frac*am;};
    for(int it=0;it<=steps;it++){
        std::fill(T.begin(),T.end(),0);std::fill(F.begin(),F.end(),0);std::fill(adj.begin(),adj.end(),0);
        for(int s=0;s<ns;s++)for(int j=0;j<nc;j++)T[s*ns+to[row[s]*nc+j]]+=P[s*nc+j];
        std::fill(pi.begin(),pi.end(),1./ns);
        for(int k=0;k<120;k++){std::fill(tmp.begin(),tmp.end(),0);for(int s=0;s<ns;s++)for(int n=0;n<ns;n++)tmp[n]+=pi[s]*T[s*ns+n];pi.swap(tmp);}
        for(int i=1;i<=nv+1;i++){
            for(int a=0;a<na;a++)for(int j=0;j<nc;j++){int n=to[a*nc+j];auto&t=term[i*nc+j];
                for(int b=0;b<3;b++){int id=kc(i,a,j,b);double x=t.end[b];
                    for(int mask=0;mask<t.n;mask++){int k0=0;double zz=evaluate(t.op[mask][0],n,b);
                        for(int k=1;k<int(t.op[mask].size());k++){double z=evaluate(t.op[mask][k],n,b);if(z<zz){k0=k;zz=z;}}
                        x+=zz;pick[std::size_t(id)*8+mask]=k0;}
                    C[id]=x;}
            }
            if(i<=nv)for(int s=0;s<ns;s++)for(int j=0;j<nc;j++)for(int b=0;b<3;b++)F[kf(i,s,b)]+=P[s*nc+j]*C[kc(i,row[s],j,b)];
        }
        double score=0;std::fill(rw.begin(),rw.end(),0);
        for(int s=0;s<ns;s++)for(int j=0;j<nc;j++){
            int n=to[row[s]*nc+j],id=kc(nv+1,row[s],j,1);double p=P[s*nc+j];if(p==0)continue;
            rw[s]+=p*(std::log(mass[j]/p)-C[id]);score+=pi[s]*p*(std::log(mass[j]/p)-C[id]);der[s*nc+j]=C[id];
            auto&t=term[(nv+1)*nc+j];for(int mask=0;mask<t.n;mask++)push(t.op[mask][pick[std::size_t(id)*8+mask]],n,1,pi[s]*p);
        }
        std::cout<<it<<" finite proposer objective "<<std::setprecision(11)<<std::exp(score)<<"\n";
        if(it==steps)break;
        std::fill(h.begin(),h.end(),0);
        for(int k=0;k<120;k++){for(int s=0;s<ns;s++){tmp[s]=rw[s];for(int n=0;n<ns;n++)tmp[s]+=T[s*ns+n]*h[n];}
            double sh=tmp[0];for(auto&x:tmp)x-=sh;tmp.swap(h);}
        for(int i=nv;i>0;i--)for(int s=0;s<ns;s++)for(int j=0;j<nc;j++){
            double p=P[s*nc+j];if(p==0)continue;int a=row[s],n=to[a*nc+j];auto&t=term[i*nc+j];
            for(int b=0;b<3;b++){double am=adj[kf(i,s,b)];if(am<1.e-20)continue;int id=kc(i,a,j,b);
                der[s*nc+j]+=am*C[id]/pi[s];for(int mask=0;mask<t.n;mask++)push(t.op[mask][pick[std::size_t(id)*8+mask]],n,b,am*p);}
        }
        for(int s=0;s<ns;s++){double sum=0;for(int j=0;j<nc;j++){
            double&x=der[s*nc+j];x=P[s*nc+j]?mass[j]*std::exp(h[to[row[s]*nc+j]]-x):0;sum+=x;}
            for(int j=0;j<nc;j++)P[s*nc+j]=(1-eta)*P[s*nc+j]+eta*der[s*nc+j]/sum;}
    }
    std::ofstream out(argv[6]);out<<nb<<" "<<gap<<" "<<cp<<" "<<cd<<" "<<ca<<" "<<nh<<" "<<ct<<" "<<cs<<" "<<cb<<"\n";
    for(int s=0;s<ns;s++){for(int j=0;j<nc;j++)out<<std::llround(1.e12*P[s*nc+j])<<" ";out<<"\n";}
}
