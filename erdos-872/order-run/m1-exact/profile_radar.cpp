#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <sstream>
#include <vector>

struct H{int cat,r;double u,m;std::array<double,4>a;};
std::mt19937_64 gen;
double unif(){return std::generate_canonical<double,53>(gen);}

struct Pack {
    const double*a;int n;double best=1,upper=1;
    double cont(int j,double left){
        while(j<n&&a[j]*(n-j)>left)left-=a[j++];
        double out=1;
        if(j<n){
            double part=left/(n-j);
            for(int q=j;q<n;q++)out*=part/a[q];
        }
        return out;
    }
    void dfs(int j,double left,double past){
        if(j==n-1){best=std::max(best,past*std::floor(left/a[j]+1.e-10));return;}
        double minnext=0;for(int k=j+1;k<n;k++)minnext+=a[k];
        int lim=std::min(10000,int(std::min(1.e7,(left-minnext)/a[j]+1.e-10)));
        for(int k=1;k<=lim;k++){
            double rem=left-k*a[j],ub=past*k*cont(j+1,rem);
            if(ub>=best+std::max(.9,best*1.e-5))dfs(j+1,rem,past*k);
            else if(k*a[j]>=left/(n-j)&&ub<best+1)break;
        }
    }
    std::pair<double,double> solve(const double*p,int m){
        a=p;n=m;best=1;upper=cont(0,1);
        if(n==1){best=upper=std::floor(1/a[0]+1.e-10);return {1/best,1/upper};}
        double left=1;int j=0;
        while(j<n&&a[j]*(n-j)>left)left-=a[j++];
        double rem=left,pr=1;
        for(int k=j;k<n;k++){double z=std::max(1.,std::floor(left/((n-j)*a[k])));pr*=z;rem-=a[k]*z;}
        best=std::max(1.,pr);
        for(int k=j;k<n;k++){
            double z=std::max(1.,std::floor(left/((n-j)*a[k])));best=std::max(best,pr*(1+std::floor(rem/a[k]+1.e-10)/z));
        }
        if(1/best-1/upper>2.e-8)dfs(0,1,1);
        return {1/best,1/std::max(best,std::floor(upper+1.e-8))};
    }
};
#include "lookahead_probe.hpp"

double append_loss(const std::vector<H>& cells,const std::array<int,9>&w,int count,int limit){
    double total=0;Pack pack;
    for(int dep=0;dep<std::min(count,limit+1);dep++){
        int first=count-dep-1;std::array<double,32>a{},b{};int len=0;double scale=1;
        for(int t=first;t<count;t++){auto&h=cells[w[t]];
            for(int k=0;k<h.r;k++)a[len++]=scale*h.a[k];
            scale*=h.u;}
        if(len>29)std::abort();
        int init=(1<<cells[w[first]].r)-1,end=(1<<(len-cells[w[count-1]].r))-1;
        for(int subset=1;subset<(1<<len);subset++)if((subset&init)!=init&&(subset&~end)){
            int n=0;for(int z=subset;z;z&=z-1)b[n++]=a[__builtin_ctz(unsigned(z))];
            total+=std::log1p(pack.solve(b.data(),n).first);
        }
    }
    return total;
}

double parent_loss(const std::vector<H>& cells,const std::array<int,9>&w,int count){
    std::array<double,32>a{},b{};int len=0;double scale=1,total=0;Pack pack;
    for(int t=0;t<count;t++){auto&h=cells[w[t]];
        for(int k=0;k<h.r;k++)a[len++]=scale*h.a[k];
        scale*=h.u;}
    if(len>29)std::abort();
    int init=(1<<cells[w[0]].r)-1;
    for(int subset=1;subset<(1<<len);subset++)if((subset&init)!=init){
        int n=0;for(int z=subset;z;z&=z-1)b[n++]=a[__builtin_ctz(unsigned(z))];
        total+=std::log1p(pack.solve(b.data(),n).first);
    }
    return total;
}

int main(int argc,char**argv){
    if(argc!=6&&argc!=7)return 2;
    std::ifstream pol(argv[1]),inp(argv[2]);long total=std::atol(argv[3]);int L=std::atoi(argv[4]);
    gen.seed(std::strtoull(argv[5],nullptr,10));std::string header;std::getline(pol,header);std::istringstream rd(header);
    int nb,gap,cp,cd,ca,nh,ct,cs,cb,c4=0,k4=0;rd>>nb>>gap>>cp>>cd>>ca>>nh>>ct>>cs>>cb;rd>>c4>>k4;
    int base=cp+cd*ca,b4=base+ct*cs*cb,nc=b4+c4*k4,ages=std::max(1,gap)+1,ns=nb*ages*nh;
    std::vector<double>P(ns*nc),cum(ns*nc),mu(nc);
    for(int s=0;s<ns;s++){double sum=0;for(int j=0;j<nc;j++){pol>>P[s*nc+j];sum+=P[s*nc+j];}
        double plus=0;for(int j=0;j<nc;j++)cum[s*nc+j]=plus+=(P[s*nc+j]/=sum);cum[(s+1)*nc-1]=1;}
    int n;inp>>n;std::vector<H>cells(n);std::vector<double>bonus(n);std::vector<std::vector<int>>ids(nc);std::vector<std::vector<double>>csum(nc);
    std::ifstream reference;if(std::getenv("M1_ORIGINAL_CELLS")){reference.open(std::getenv("M1_ORIGINAL_CELLS"));int m;reference>>m;if(m!=n)return 2;}
    for(int i=0;i<n;i++){
        auto&h=cells[i];double l,r;inp>>h.cat>>l>>r;h.u=(l+r)/2e9;h.r=0;
        for(int k=0;k<(c4?4:3);k++){inp>>l>>r;if(r){h.a[k]=(l+r)/2e9;h.r++;}}
        h.a[h.r-1]=1-h.u;for(int k=0;k<h.r-1;k++)h.a[h.r-1]-=h.a[k];
        inp>>h.m;
        if(reference.is_open()){double orig=0;for(int q=0;q<(c4?12:10);q++)reference>>orig;bonus[i]=std::log(orig/h.m);}
        h.m/=1.e16;ids[h.cat].push_back(i);csum[h.cat].push_back(mu[h.cat]+=h.m);
    }
    if(auto nstr=std::getenv("M1_PARTICLES")){
        int parts=std::atoi(nstr);double dc=std::getenv("M1_TILT")?std::atof(std::getenv("M1_TILT")):0;
        if(L<1||L>6||parts<2||total<2||total>1000000)return 2;
        bool gauged=std::getenv("M1_PARENT_GAUGE");
        struct Sample{int s=0,k=0;std::array<int,9>w{};std::array<double,9>lik{};};
        std::vector<Sample>x(parts),y(parts);std::vector<double>z(parts),means;
        for(int t=0;t<total;t++){
            double norm=0;
            for(int p=0;p<parts;p++){
                auto& b=x[p];int s=b.s;
                int j=std::lower_bound(cum.begin()+s*nc,cum.begin()+(s+1)*nc,unif())-cum.begin()-s*nc;
                int k=std::lower_bound(csum[j].begin(),csum[j].end(),unif()*mu[j])-csum[j].begin();
                if(b.k==L+1){std::move(b.w.begin()+1,b.w.begin()+b.k,b.w.begin());
                    std::move(b.lik.begin()+1,b.lik.begin()+b.k,b.lik.begin());--b.k;}
                int id=ids[j][k];b.w[b.k++]=id;
                int age=s/nh/nb,bi=s/nh%nb;
                int sn=j<cp?std::min(ages-1,age+1)*nb+j*nb/cp:j<base?(j-cp)/ca*nb/cd:
                       j<b4?(j-base)/(cs*cb)*nb/ct:(j-b4)/k4*nb/c4;
                b.s=sn*nh+bi*nh/nb;
                b.lik[b.k-1]=std::log(mu[j]/P[s*nc+j])+bonus[id]-dc*std::log(cells[id].u);
                double lg=gauged?(b.k<=L?0:b.lik[0]-parent_loss(cells,b.w,b.k)):b.lik[b.k-1]-append_loss(cells,b.w,b.k,L);
                z[p]=norm+=std::exp(lg);
            }
            if(t>=12)means.push_back(std::log(norm/parts));
            int k=0;double start=unif();
            for(int p=0;p<parts;p++){double pos=(p+start)*norm/parts;while(k+1<parts&&z[k]<pos)++k;y[p]=x[k];}
            x.swap(y);
        }
        double av=0,var=0;for(double a:means)av+=a;av/=means.size();
        for(double a:means)var+=(a-av)*(a-av);
        var/=means.size();
        std::cout<<std::setprecision(10)<<"particle finite-depth rho "<<std::exp(av)<<" stepwise iid-SE "
                 <<std::exp(av)*std::sqrt(var/means.size())<<" steps "<<means.size()<<" depth "<<L<<"\n";
        return 0;
    }
    std::vector<int>seq(total+L+100),prior(seq.size());std::vector<double>lik(seq.size());int state=0;
    for(std::size_t i=0;i<seq.size();i++){
        prior[i]=state;int j=std::lower_bound(cum.begin()+state*nc,cum.begin()+(state+1)*nc,unif())-cum.begin()-state*nc;
        int idx=std::lower_bound(csum[j].begin(),csum[j].end(),unif()*mu[j])-csum[j].begin();
        seq[i]=ids[j][idx];lik[i]=std::log(mu[j]/P[state*nc+j])+bonus[seq[i]];
        int age=state/nh/nb,bi=state/nh%nb;
        int next=j<cp?std::min(ages-1,age+1)*nb+j*nb/cp:j<base?(j-cp)/ca*nb/cd:
                 j<b4?(j-base)/(cs*cb)*nb/ct:(j-b4)/k4*nb/c4;
        state=next*nh+bi*nh/nb;
    }
    double tot=0,diff=0;std::array<double,32>by{};Pack pack;
    std::vector<long>count(ages*nh*nc);std::vector<double>cost(count.size());
    if(std::getenv("M1_LOOKAHEAD_COMPARE")){
        double o[4][5]={};
        for(int i=100;i<100+total;i++){
            std::array<int,9>w{};for(int k=0;k<=L;k++)w[k]=seq[i+k];
            int r=cells[w[0]].r-1;double full=parent_loss(cells,w,L+1);
            for(int k=2;k<=4;k++)o[r][k]+=full-lookahead_loss(cells,w,k);
        }
        for(int k=2;k<=4;k++){
            std::cout<<"known successor heads "<<k-1<<" missing total parent loss per unconditional step by rank";
            for(int r=0;r<4;r++)std::cout<<" "<<o[r][k]/total;
            std::cout<<"\n";
        }
        return 0;
    }
    for(int i=100;i<100+total;i++){
        std::array<double,32>a{},b{};std::array<int,32>dep{};int len=0;double scale=1;
        for(int t=0;t<=L;t++){auto&h=cells[seq[i+t]];
            for(int k=0;k<h.r;k++){a[len]=scale*h.a[k];dep[len++]=t;}
            scale*=h.u;}
        if(len>=30)return 2;
        auto &root=cells[seq[i]];int beg=(1<<root.r)-1;
        int sid=((prior[i]/nh/nb)*nh+(prior[i]/nh%nb)*nh/nb)*nc+root.cat;++count[sid];
        for(int subset=1;subset<(1<<len);subset++)if((subset&beg)!=beg){
            int bits=0,dd=0;for(int z=subset;z;z&=z-1){int j=__builtin_ctz(unsigned(z));b[bits++]=a[j];dd=dep[j];}
            int k0=argc==7?std::max(0,bits-std::atoi(argv[6])):0;double cap=1;
            for(int k=0;k<k0;k++)cap-=b[k];
            if(k0)for(int k=k0;k<bits;k++)b[k]/=cap;
            auto p=pack.solve(b.data()+k0,bits-k0);double x=std::log1p(p.first),d=std::log1p(p.second);
            by[dd]+=x;diff+=x-d;cost[sid]+=x;
        }
        tot+=lik[i];
    }
    std::cout<<std::setprecision(10)<<"sample loglik avg "<<tot/total<<"\n";
    for(int j=0;j<=L;j++){tot-=by[j];std::cout<<"depth "<<j<<" mean added logcost "<<by[j]/total<<" truncated free energy "<<std::exp(tot/total)<<"\n";}
    std::cout<<"packing optimization range (log) <= "<<diff/total<<"\n";
    if(auto path=std::getenv("M1_RAW_COST")){std::ofstream out(path);
        for(int a=0;a<ages*nh;a++)for(int j=0;j<nc;j++)out<<a<<" "<<j<<" "<<count[a*nc+j]<<" "<<std::setprecision(16)<<cost[a*nc+j]<<"\n";}
}
