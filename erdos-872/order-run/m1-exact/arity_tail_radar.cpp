#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <random>

double capacity(const std::array<double,16>& a,int n,double budget,bool slack){
    int j=0;while(j<n&&a[j]*(n-j+slack)>budget){budget-=a[j++];}
    if(budget<=0)return 0;
    if(j==n)return slack?budget:1;
    double x=budget/(n-j+slack),out=slack?x:1;
    for(;j<n;j++)out*=x/a[j];
    return out;
}

int main(int argc,char**argv){
    if(argc!=5)return 2;
    int k=std::atoi(argv[1]),n=std::atoi(argv[2]),cluster=std::atoi(argv[4]);double c=std::atof(argv[3]);
    if(k<2||k>14)return 2;
    std::mt19937_64 rng(872);
    auto rnd=[&](){return std::generate_canonical<double,53>(rng);};
    double sum=0,sum2=0,raw=0,pow3=0;
    for(int trial=0;trial<n;trial++){
        std::array<double,16>s{},x{},a{};
        s[0]=std::pow(rnd(),1/(2-c));x[0]=1;
        double w=std::pow(1+s[0],c-1)/(2-c),bud=1+s[0];
        for(int j=1;j<k;j++){
            s[j]=1+s[j-1]*rnd();x[j]=x[j-1]*(1+s[j-1])/s[j];
            w*=std::pow(s[j],-c)*std::pow(1+s[j],c-1)*(j==1?1:s[j-1]);bud+=x[j];
        }
        raw+=w;
        double l=0;
        for(int mask=0;mask<(1<<k)-1;mask++){
            int sz=0;for(int j=k-1;j>=0;j--)if((mask>>j)&1)a[sz++]=x[j];
            double b=0,cs=0;int mx=cluster?int(bud/x[k-1]):0;
            for(int h=0;h<=mx;h++){
                double v=std::ldexp(1.,h),rem=bud-h*x[k-1];
                b=std::max(b,v*capacity(a,sz,rem,false));cs=std::max(cs,v*capacity(a,sz,rem,true));
            }
            if(mask)l+=std::log1p(1/std::max(1.,std::floor(b+1.e-8)));
            l+=std::log1p(s[0]/cs);
        }
        double y=w*std::exp(-l);sum+=y;sum2+=y*y;pow3+=y*std::pow(1+s[k-1],3);
    }
    double mean=sum/n;
    std::cout<<std::setprecision(10)<<"k "<<k<<" unknown-prefix mode "<<cluster<<" raw "<<raw/n
             <<" own+all-later-single upper-formula radar "<<mean<<" se "<<std::sqrt(std::max(0.,sum2/n-mean*mean)/n)
             <<" weighted (1+s)^3 "<<pow3/n<<"\n";
}
