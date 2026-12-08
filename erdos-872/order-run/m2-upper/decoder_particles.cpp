#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;

struct Node { vector<double> x; double z=1; };
struct Root { vector<double> a; double u,w; };
mt19937_64 rng;
double uni() { return ((rng() >> 11)+.5)*0x1p-53; }

Root composite() {
    for (;;) {
        vector<double> a;
        double rest=1;
        for (int i=0;;++i) {
            double v=rest*uni();
            rest-=v;
            a.insert(lower_bound(a.begin(),a.end(),v,greater<double>()),v);
            double R=1;
            bool done=false;
            for (size_t j=0;j<a.size() && a[j]>rest;++j) {
                R-=a[j];
                if(a[j]>R) {
                    if(j) {
                        a.resize(j+1);
                        return {a,max(R,1e-16),1};
                    }
                    done=true;break;
                }
            }
            if(done)break;
            if(i>120) throw runtime_error("unresolved rare GEM tail");
        }
    }
}

Root root(double c,bool prime_only) {
    double p=prime_only?1:.72;
    if(uni()<p) {
        double u=.5*pow(uni(),1/(1-c));
        return {{1-u},u,pow(.5,1-c)/((1-c)*(1-u)*p)};
    }
    auto r=composite();
    r.w=(1-log(2.))/(1-p)*pow(r.u,-c);
    return r;
}

double continuous(const double* x,int n,double R,double* values=nullptr) {
    int i=0;
    while(i<n-1 && x[i]>=R/(n-i)) {if(values)values[i]=1;R-=x[i++];}
    double w=R/(n-i),prod=1;
    for(;i<n;++i){double v=max(1.,w/x[i]);prod*=v;if(values)values[i]=v;}
    return prod;
}

double clone_g(const double* x,int n,int mode) {
    if(n==1)return 1/floor(1/x[0]+1e-12);
    double B[16],v=continuous(x,n,1,B);
    if(n==2 && x[0]>.005) {
        double best=1;
        int lim=floor((1-x[1])/x[0]+1e-12);
        for(int j=1;j<=lim;++j)best=max(best,j*floor((1-j*x[0])/x[1]+1e-12));
        return 1/best;
    }
    if(mode==1) {
        if(x[0]>.015) {
            double best=0;
            int lim=floor((1-accumulate(x+1,x+n,0.))/x[0]+1e-11);
            for(int j=1;j<=lim;++j)
                best=max(best,j*continuous(x+1,n-1,1-j*x[0]));
            if(best>=1)v=best;
        }
        return 1/v;
    }
    double r=1,prod=1;
    for(int j=0;j<n;++j){B[j]=max(1.,floor(B[j]+1e-12));r-=B[j]*x[j];prod*=B[j];}
    for(int t=0;t<n+2;++t) {
        int best=-1;double hi=0;
        for(int j=0;j<n;++j) if(x[j]<=r+1e-13 && log1p(1/B[j])/x[j]>hi)
            {hi=log1p(1/B[j])/x[j];best=j;}
        if(best<0)break;
        double step=t==n+1?floor((r+1e-13)/x[best]):1;
        prod*=1+step/B[best];B[best]+=step;r-=step*x[best];
    }
    return 1/prod;
}

struct Eval {
    int mode,rank,m,core;
    vector<double> x;
    double a[16]{},loss=0;
    void rec(int at,int n,int heads,double sum,double product) {
        for(int j=at;j<int(x.size());++j) {
            a[n]=x[j];
            int k=n+1,hh=heads+(j<core);
            if(hh==m)continue;
            double s=sum+x[j],z=product*x[j],g=0;
            if(mode>=15&&mode<=18) {
                double R=1;int i=0;
                while(i<k && a[i]>1-s){R-=a[i++];}
                int d=k-i;
                if(!d)g=1;
                else if(d==1)g=1/floor(R/a[i]+1e-12);
                else if(mode>=16 && a[k-1]+a[k-2]>1-s)
                    g=1/(1+floor((1-s)/a[k-1]+1e-12));
                else if(mode>=17&&d==2){
                    int end=int(floor((R-a[k-1])/a[i]+1e-12));double m=1;
                    for(int j=1;j<=end;++j)m=max(m,j*floor((R-j*a[i])/a[k-1]+1e-12));
                    g=1/m;
                }else if(mode==18&&d>=3&&3*a[i]>R){
                    g=d/3.;for(int t=i+1;t<k;++t)g*=2*d*a[t]/(3*(R-a[i]));
                }else {g=1;for(int t=i;t<k;++t)g*=d*a[t]/R;}
            } else if(mode>=12) {
                double tail=0;bool good=true;
                for(int l=k-1;l>=0;--l) {if(a[l]<=tail)good=false;tail+=a[l];}
                if(k==1)g=clone_g(a,1,0);
                else if(good)g=1./continuous(a,k,1.);
                else if(mode==12 && k==3)g=27*z;
            } else g=clone_g(a,k,mode);
            loss+=log1p(g);
            if(k<rank)rec(j+1,k,hh,s,z);
        }
    }
};

int main(int argc,char**v){
    if(argc!=9){cerr<<"usage: c samples depth seed cutoff rank mode prime_only\n";return 2;}
    double c=atof(v[1]),epsilon=atof(v[5]);
    int N=atoi(v[2]),depth=atoi(v[3]),rank=atoi(v[6]),mode=atoi(v[7]);
    if(rank<1||rank>15||(mode!=0&&mode!=1&&mode!=12&&mode!=14&&(mode<15||mode>18)))return 2;
    bool prime_only=atoi(v[8]);
    rng.seed(strtoull(v[4],nullptr,10));
    vector<Node> bank(N);vector<double> cw(N);for(int i=0;i<N;++i)cw[i]=(i+1.)/N;
    double log_sum=0;int count=0;
    for(int d=1;d<=depth;++d) {
        vector<Node> nn(N);
        vector<double> w(N);
        double total=0,sq=0,big=0,tail=0;
        for(int i=0;i<N;++i) {
            const auto& kid=bank[min(int(lower_bound(cw.begin(),cw.end(),uni())-cw.begin()),N-1)];
            auto r=root(c,prime_only);
            Eval e{};e.mode=mode;e.rank=rank;e.m=int(r.a.size());
            for(double x:r.a)if(x>=epsilon)e.x.push_back(x);
            e.core=e.x.size();
            for(double x:kid.x)if(r.u*x>=epsilon)e.x.push_back(r.u*x);
            nn[i].z=r.u*kid.z;
            double omitted=max(0.,1-nn[i].z-accumulate(e.x.begin(),e.x.end(),0.));
            e.rec(0,0,0,0,1);
            e.loss+=omitted;
            w[i]=r.w*exp(-e.loss);
            nn[i].x=move(e.x);
            total+=w[i];sq+=w[i]*w[i];big=max(big,w[i]);tail+=omitted;
        }
        double v=0;for(int i=0;i<N;++i){v+=w[i];cw[i]=v/total;}
        bank.swap(nn);
        if(d>depth/2){log_sum+=log(total/N);++count;}
        printf("%d %.8f %.8f %.6f %.5f %.5f\n",d,total/N,count?exp(log_sum/count):0,
                total*total/(N*sq),big/(total/N),tail/N);
    }
}
