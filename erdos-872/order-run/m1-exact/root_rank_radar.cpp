#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <unordered_map>
#include <vector>

struct R {
    int r;
    double u,m;
    std::array<double,3> a;
    std::array<double,8> sum{},lo{};
    void init(){
        for(int h=1;h<(1<<r);h++){
            lo[h]=1;
            for(int j=0;j<r;j++)if((h>>j)&1){sum[h]+=a[j];lo[h]=std::min(lo[h],a[j]);}
        }
    }
};

std::vector<R> make(int p,int d,int ca,int t,int cb,double c){
    std::vector<R> roots;
    for(int i=0;i<p;i++){
        double u=.5*std::pow((i+.5)/p,1/(1-c));
        roots.push_back({1,u,std::pow(.5,1-c)/((1-c)*p*(1-u)),{1-u,0,0}});
    }
    for(int i=0;i<d;i++){
        double u=std::pow((i+.5)/d,1/(2-c))/3,lo=(1-u)/2,hi=std::min(.5,1-2*u);
        for(int j=0;j<ca;j++){
            double a=lo+(hi-lo)*(j+.5)/ca,b=1-u-a;
            roots.push_back({2,u,std::pow(1./3,2-c)*(hi-lo)/((2-c)*d*ca*u*a*b),{a,b,0}});
        }
    }
    for(int i=0;i<t;i++){
        double u=(i+.5)/(4*t),lo=(1-u)/3,hi=std::min(.5,1-3*u);
        for(int j=0;j<ca;j++){
            double a=lo+(hi-lo)*(j+.5)/ca,l=(1-u-a)/2,h=std::min({a,(1-a)/2,1-2*u-a});
            if(h<=l)continue;
            for(int k=0;k<cb;k++){
                double b=l+(h-l)*(k+.5)/cb,z=1-u-a-b;
                roots.push_back({3,u,std::pow(u,-c)*(hi-lo)*(h-l)/(4*t*ca*cb*a*b*z),{a,b,z}});
            }
        }
    }
    for(auto& x:roots)x.init();
    return roots;
}

double cap(double rem,double z,double other){
    double k=std::min(1e14,std::max(1.,std::floor((rem-other)/z)));
    return k/(k+1);
}

double charge(const std::vector<R>& rs,const std::array<int,8>& word,int l,bool tail){
    auto& z=rs[word[l]];
    double out=1;
    for(int mask=1;mask<(1<<z.r)-1;mask++)
        out*=cap(1,z.lo[mask],z.sum[mask]-z.lo[mask]);
    std::array<double,32768> a,b;
    for(int j=0;j<l;j++){
        a[0]=0;int n=1;double rem=1;
        for(int h=j;h<l;h++){
            auto& x=rs[word[h]];int m=(1<<x.r)-(h==j);
            if(n*m>int(a.size()))std::abort();
            for(int s=0;s<n;s++)for(int v=0;v<m;v++)b[s*m+v]=a[s]+rem*x.sum[v];
            n*=m;std::copy_n(b.begin(),n,a.begin());rem*=x.u;
        }
        for(int s=0;s<n;s++)for(int mask=1;mask<(1<<z.r);mask++)
            out*=cap(1-a[s],rem*z.lo[mask],rem*(z.sum[mask]-z.lo[mask]));
        if(tail&&!j)
            for(int s=0;s<n;s++)for(int mask=0;mask<(1<<z.r);mask++){
                double free=1-a[s]-rem*z.sum[mask];
                out*=free/(free+rem*z.u);
            }
    }
    return out;
}

int main(int argc,char**argv){
    if(argc!=9&&argc!=10)return 2;
    int p=std::atoi(argv[1]),d=std::atoi(argv[2]),ca=std::atoi(argv[3]),t=std::atoi(argv[4]);
    int cb=std::atoi(argv[5]),l=std::atoi(argv[6]),gap=std::atoi(argv[7]);double c=std::atof(argv[8]);
    if(l<1||l>6||gap<0||p<1||d<0||t<0||ca<1||cb<1)return 2;
    auto rs=make(p,d,ca,t,cb,c);int g=rs.size();
    long long base=1;for(int i=0;i<l;i++)base*=g;
    std::vector<long long> keys;std::unordered_map<long long,int> idx;
    auto add=[&](long long k){
        auto a=idx.emplace(k,int(keys.size()));
        if(a.second)keys.push_back(k);
        return a.first->second;
    };
    add(gap*base);
    std::vector<int> next,st;std::vector<double> wt;
    for(std::size_t s=0;s<keys.size();s++){
        st.push_back(next.size());
        int since=keys[s]/base;long long digits=keys[s]%base,head=digits;
        std::array<int,8> word{};
        for(int i=l-1;i>=0;i--){word[i]=head%g;head/=g;}
        for(int j=0;j<g;j++){
            if(rs[j].r>1&&since<gap)continue;
            int ns=rs[j].r>1?0:std::min(gap,since+1);word[l]=j;
            next.push_back(add(ns*base+(digits*g+j)%base));wt.push_back(rs[j].m*charge(rs,word,l,argc==10));
        }
        if(next.size()>3e7)return 2;
    }
    st.push_back(next.size());std::vector<double> x(keys.size(),1),y(keys.size());double norm=1;
    for(int it=0;it<44;it++){
        for(std::size_t s=0;s<keys.size();s++){
            double v=0;for(int e=st[s];e<st[s+1];e++)v+=wt[e]*x[next[e]];
            y[s]=v;
        }
        norm=y[0];for(double& v:y)v/=norm;x.swap(y);
    }
    std::cout<<std::setprecision(11)<<"c="<<c<<" states="<<keys.size()<<" edges="<<wt.size()<<" approximate rho="<<norm<<"\n";
}
