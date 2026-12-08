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
