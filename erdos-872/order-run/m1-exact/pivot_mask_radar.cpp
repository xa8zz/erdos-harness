#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <vector>

int main(int argc,char** argv){
    if(argc!=5) return 2;
    const int g=std::atoi(argv[1]),l=std::atoi(argv[2]);
    const double u_max=std::atof(argv[3]),c=std::atof(argv[4]);
    if(g<2||l<1||l>8||std::pow(g,l+1)>8e6) return 2;
    int size=1;
    for(int j=0;j<l;++j)size*=g;
    const int masks=1<<l;
    const int last=masks-1;
    constexpr int kinds=12;
    std::vector<std::array<double,kinds>> kernel(std::size_t(size)*g);
    std::vector<double> u(g),wt(g);
    for(int j=0;j<g;j++){
        u[j]=u_max*std::pow((j+.5)/g,1/(1-c));
        wt[j]=std::pow(u_max,1-c)/((1-c)*g*(1-u[j]));
    }
    std::vector<double> mass(masks),cost(masks),dyad(masks);
    for(int s=0;s<size;s++){
        int z=s;
        std::array<double,8> digit{};
        for(int j=l-1;j>=0;j--){digit[j]=u[z%g];z/=g;}
        double rem=1;
        mass[0]=0;
        for(int j=0;j<l;j++){
            double x=rem*(1-digit[j]);
            for(int h=0;h<(1<<j);h++)mass[h+(1<<j)]=mass[h]+x;
            rem*=digit[j];
        }
        for(int j=0;j<g;j++){
            double pivot=rem*(1-u[j]);
            double prod=1,e_d=0,e_i=0,e_ref=0,e_last=0;
            std::array<double,3> np{1,1,1},sf{};
            int near=(1<<(l-1))-1;
            double last_b=0,cell=1e200,earlier=0;
            for(int h=0;h<last;h++){
                double k=std::max(1.,std::floor((1-mass[h])/pivot));
                cost[h]=1/(k+1);
                int power;
                std::frexp(k+1,&power);
                dyad[h]=std::ldexp(1.,power-1);
                prod*=1-cost[h];
                e_d+=1/dyad[h];
                e_i+=cost[h];
                e_ref+=((1<<(l-__builtin_popcount(unsigned(h))))-1)*cost[h];
                int distance=l-__builtin_ctz(unsigned(last-h));
                for(int w=0;w<3;w++){
                    if(distance<=w+1)np[w]*=1-cost[h];
                    else sf[w]+=1/dyad[h];
                }
                if(h==near)last_b=k;
                else{
                    e_last+=1/dyad[h];
                    if((h&near)==h)cell=std::min(cell,dyad[h]);
                    earlier+=cost[h];
                }
            }
            double local=(cell>1e100)?1/(last_b+1):std::ceil(cell/(last_b+1))/cell;
            double last_loss=e_last+std::min(local,1/dyad[near]);
            auto& k=kernel[std::size_t(s)*g+j];
            k={prod,std::max(0.,1-e_i),std::max(0.,1-e_d),std::max(0.,1-e_ref),
               std::max(0.,1-last_loss),std::max(0.,(1-cost[near])*(1-earlier))};
            for(int w=0;w<3;w++){
                k[6+2*w]=std::max(0.,np[w]-sf[w]);
                k[7+2*w]=np[w]*std::max(0.,1-sf[w]);
            }
        }
    }
    for(int h=0;h<kinds;h++){
        std::vector<double> a(size,1),b(size);
        double lo=0,hi=0,norm=1;
        for(int it=0;it<40;it++){
            lo=1e50;hi=0;
            for(int s=0;s<size;s++){
                double v=0;
                for(int j=0;j<g;j++)v+=kernel[std::size_t(s)*g+j][h]*wt[j]*a[(s*g+j)%size];
                b[s]=v;
                if(a[s]>1e-200){
                    double ratio=v/a[s];
                    lo=std::min(lo,ratio);hi=std::max(hi,ratio);
                }
            }
            norm=b[0];
            for(double& v:b)v/=norm;
            a.swap(b);
            if(hi-lo<1e-10)break;
        }
        const char* names[]={"product","raw_bplus1","dyadic","arbitrary_refinement","last_refines_dyad","fictitious_last_product","D1_subtract","D1_multiply","D2_subtract","D2_multiply","D3_subtract","D3_multiply"};
        std::cout<<names[h]<<" "<<std::setprecision(10)<<norm<<"\n";
    }
}
