#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <vector>

struct Root { double u,a,b,mass; bool paired() const {return b>0;} };

double theta(double k){return k/(k+1);}

double charge(const std::vector<Root>& roots,const std::array<int,8>& hist,int d){
    const auto& end=roots[hist[d]];
    double out=end.paired()?theta(std::floor(1/end.a))*theta(std::floor(1/end.b)):1;
    std::array<double,4096> sums,next;
    for(int j=0;j<d;j++){
        sums[0]=0;
        int n=1;
        double rem=1;
        for(int k=j;k<d;k++){
            const auto& v=roots[hist[k]];
            int t=0;
            for(int i=0;i<n;i++){
                next[t++]=sums[i];
                if(v.paired()||k!=j)next[t++]=sums[i]+rem*v.a;
                if(v.paired()){
                    next[t++]=sums[i]+rem*v.b;
                    if(k!=j)next[t++]=sums[i]+rem*(v.a+v.b);
                }
            }
            n=t;
            std::copy_n(next.begin(),n,sums.begin());
            rem*=v.u;
        }
        const auto cap=[&](double free,double x){
            return theta(std::min(1e13,std::floor(free/x)));
        };
        for(int i=0;i<n;i++){
            double free=1-sums[i];
            out*=cap(free,rem*end.a);
            if(end.paired())out*=cap(free,rem*end.b)*cap(free-rem*end.a,rem*end.b);
        }
    }
    return out;
}

int main(int argc,char**argv){
    if(argc!=7)return 2;
    int g=std::atoi(argv[1]),h=std::atoi(argv[2]),aw=std::atoi(argv[3]);
    int depth=std::atoi(argv[4]),gap=std::atoi(argv[5]);
    double c=std::atof(argv[6]);
    if(depth<1||depth>6||g<1||h<0||aw<1||gap<0)return 2;
    std::vector<Root> roots;
    for(int i=0;i<g;i++){
        double u=.5*std::pow((i+.5)/g,1/(1-c));
        roots.push_back({u,1-u,0,std::pow(.5,1-c)/((1-c)*g*(1-u))});
    }
    for(int i=0;i<h;i++){
        double u=std::pow((i+.5)/h,1/(2-c))/3;
        double lo=(1-u)/2, hi=std::min(.5,1-2*u);
        for(int k=0;k<aw;k++){
            double a=lo+(hi-lo)*(k+.5)/aw,b=1-u-a;
            double w=std::pow(1./3,2-c)*(hi-lo)/((2-c)*h*aw*u*a*b);
            roots.push_back({u,a,b,w});
        }
    }
    int z=int(roots.size()),size=1;
    if(std::pow(z,depth+1)>8e6)return 2;
    for(int j=0;j<depth;j++)size*=z;
    std::vector<double> kernel(std::size_t(size)*z);
    for(int s=0;s<size;s++){
        std::array<int,8> hist{};
        int p=s;
        for(int i=depth-1;i>=0;i--){hist[i]=p%z;p/=z;}
        for(int j=0;j<z;j++){
            hist[depth]=j;
            kernel[std::size_t(s)*z+j]=roots[j].mass*charge(roots,hist,depth);
        }
    }
    int full=size*(gap+1);
    std::vector<double> x(full,1),y(full);
    double m=0;
    for(int it=0;it<55;it++){
        for(int i=0;i<full;i++){
            int s=i%(size),since=i/size;
            double sum=0;
            for(int j=0;j<z;j++){
                if(roots[j].paired()&&since<gap)continue;
                int t=roots[j].paired()?0:std::min(gap,since+1);
                sum+=kernel[std::size_t(s)*z+j]*x[t*size+(s*z+j)%size];
            }
            y[i]=sum;
        }
        m=y[0];
        for(double& p:y)p/=m;
        x.swap(y);
    }
    std::cout<<std::setprecision(12)<<"finite-memory single-pivot rho "<<m<<"\n";
}
