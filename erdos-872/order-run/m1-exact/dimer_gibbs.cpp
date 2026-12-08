#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>

struct Root {
    double u,a,b,m;
    bool paired() const {return b>0;}
    std::array<double,4> sums() const {return {0,a,b,a+b};}
    int masks() const {return paired()?4:2;}
};

double cost(double budget,double z) {
    if(z<1e-12)return 0;
    return std::log1p(1./std::max(1.,std::floor(budget/z)));
}

double inside(const Root& h,double budget,double scale){
    double p=cost(budget,scale*h.a);
    if(h.paired())p+=cost(budget,scale*h.b)+cost(budget-scale*h.a,scale*h.b);
    return p;
}

double head(const Root& r){
    return r.paired()?cost(1,r.a)+cost(1,r.b):0.;
}

double cross(const Root& h,const Root& t){
    double l=inside(t,1,h.u);
    if(h.paired())l+=inside(t,1-h.a,h.u)+inside(t,1-h.b,h.u);
    return l;
}

struct Gibbs {
    int g,dp,da,nv,nb,gap,nc,ns,nh;
    double c;
    std::vector<Root> cell,rep;
    std::vector<double> kernel,base,W;
    std::vector<int> dest;
    Gibbs(int g_,int dp_,int da_,int nv_,int nb_,int gap_,double c_):
        g(g_),dp(dp_),da(da_),nv(nv_),nb(nb_),gap(gap_),c(c_){
        for(int i=0;i<g;i++){
            double l=.5*std::pow(double(i)/g,3),r=.5*std::pow(double(i+1)/g,3);
            double u=.5*std::pow((i+.5)/g,3);
            cell.push_back({u,1-u,0,(std::pow(r,1-c)-std::pow(l,1-c))/((1-c)*(1-u))});
        }
        for(int i=0;i<dp;i++){
            double u=(i+.5)/(3*dp),lo=(1-u)/2,hi=std::min(.5,1-2*u);
            double w=(std::pow(double(i+1)/(3*dp),2-c)-std::pow(double(i)/(3*dp),2-c))/(2-c);
            for(int j=0;j<da;j++){
                double a=lo+(hi-lo)*(j+.5)/da,b=1-u-a;
                cell.push_back({u,a,b,w*(hi-lo)/(da*u*a*b)});
            }
        }
        nh=std::getenv("M1_HIST")?std::atoi(std::getenv("M1_HIST")):1;
        nc=cell.size();ns=(std::max(1,gap)+1)*nb*nh;
        for(int s=0;s<ns;s++){
            int sb=s/nh;
            bool pair=sb/nb==0;
            double zz=(sb%nb+.5)/nb;
            double u=pair?zz/3:.5*zz*zz*zz;
            double a=((1-u)/2+std::min(.5,1-2*u))/2;
            rep.push_back({u,pair?a:1-u,pair?1-u-a:0,0});
        }
        base.resize(ns*nc);dest.resize(ns*nc);
        for(int s=0;s<ns;s++)for(int j=0;j<nc;j++){
            const auto& t=cell[j];
            int sb=s/nh;
            int age=t.paired()?0:std::min(std::max(1,gap),sb/nb+1);
            int b=int((t.paired()?3*t.u:std::cbrt(2*t.u))*nb);
            dest[s*nc+j]=(age*nb+std::min(nb-1,b))*nh+(sb%nb)*nh/nb;
            base[s*nc+j]=((!t.paired()||sb/nb>=gap)?t.m*std::exp(-head(t)-cross(rep[s],t)):0);
        }
    }
    double eval(double A,double B,double w,int steps){
        kernel=base;
        for(int s=0;s<ns;s++)for(int j=0;j<nc;j++){
            auto& e=cell[j];
            kernel[s*nc+j]*=std::exp(-(e.paired()?B:A)*e.u)*(e.paired()?w:1);
        }
        std::vector<double> f(ns,1),tmp(ns),T(ns*ns);
        for(int s=0;s<ns;s++)for(int j=0;j<nc;j++)T[s*ns+dest[s*nc+j]]+=kernel[s*nc+j];
        for(int it=0;it<150;it++){
            for(int s=0;s<ns;s++){tmp[s]=0;for(int n=0;n<ns;n++)tmp[s]+=T[s*ns+n]*f[n];}
            double norm=tmp[ns-1];for(double& v:tmp)v/=norm;tmp.swap(f);
        }
        std::fill(T.begin(),T.end(),0);
        for(int s=0;s<ns;s++){
            double z=0;
            for(int j=0;j<nc;j++)z+=(kernel[s*nc+j]*=f[dest[s*nc+j]]);
            for(int j=0;j<nc;j++)T[s*ns+dest[s*nc+j]]+=(kernel[s*nc+j]/=z);
        }
        for(int step=0;;step++){
        std::vector<double> p(ns,1./ns);
        for(int it=0;it<150;it++){
            std::fill(tmp.begin(),tmp.end(),0);
            for(int s=0;s<ns;s++)for(int n=0;n<ns;n++)tmp[n]+=p[s]*T[s*ns+n];
            p.swap(tmp);
        }
        std::vector<double> F((nv+1)*ns),adj(F.size()),dd(kernel.size()),row(ns),pot(ns);
        auto val=[&](double v,int state){
            v=std::min(double(nv),std::max(0.,v*nv));int i=std::min(nv-1,int(v));
            return F[i*ns+state]*(i+1-v)+F[(i+1)*ns+state]*(v-i);
        };
        auto put=[&](double v,int s,double mass){
            v=std::min(double(nv),std::max(0.,v*nv));int i=std::min(nv-1,int(v));
            adj[i*ns+s]+=mass*(i+1-v);adj[(i+1)*ns+s]+=mass*(v-i);
        };
        for(int s=0;s<ns;s++)F[ns+s]=1.3/nv;
        for(int i=2;i<=nv;i++){
            double v=double(i)/nv;
            for(int j=0;j<nc;j++){
                auto& t=cell[j];auto sub=t.sums();double l=inside(t,1+1/v,1);
                for(int s=0;s<ns;s++){
                    int n=dest[s*nc+j];double a=l;
                    for(int h=0;h<t.masks();h++)a+=val(t.u*v/(1+v*(1-t.u-sub[h])),n);
                    F[i*ns+s]+=kernel[s*nc+j]*a;
                }
            }
        }
        double z=0,freq=0;
        for(int s=0;s<ns;s++)for(int j=0;j<nc;j++){
            auto& t=cell[j];double k=kernel[s*nc+j];if(!k)continue;
            int n=dest[s*nc+j]; double l=head(t)+val(t.u/(1-t.u),n);
            if(t.paired())l+=val(t.u/t.a,n)+val(t.u/t.b,n);
            double a=std::log(t.m/k)-l;
            row[s]+=k*a;z+=p[s]*k*a;
            dd[s*nc+j]=l;
            double v=p[s]*k;
            put(t.u/(1-t.u),n,v);
            if(t.paired()){put(t.u/t.a,n,v);put(t.u/t.b,n,v);}
            if(t.paired())freq+=p[s]*k;
        }
        std::cout<<std::setprecision(11)<<"it="<<step<<" geometric "<<std::exp(z)<<"  dimer "<<freq<<"\n";
        if(step==steps)return z;
        for(int it=0;it<150;it++){
            for(int s=0;s<ns;s++){
                tmp[s]=row[s]-z;for(int n=0;n<ns;n++)tmp[s]+=T[s*ns+n]*pot[n];
            }
            double shift=tmp.back();for(auto& a:tmp)a-=shift;pot.swap(tmp);
        }
        for(int i=nv;i>=2;i--){
            double v=double(i)/nv;
            for(int j=0;j<nc;j++){
                auto& t=cell[j];auto sub=t.sums();double l=inside(t,1+1/v,1);
                for(int s=0;s<ns;s++){
                    double k=kernel[s*nc+j];if(!k||p[s]<1e-20)continue;
                    int n=dest[s*nc+j];double a=l,am=adj[i*ns+s];
                    for(int h=0;h<t.masks();h++){
                        double vv=t.u*v/(1+v*(1-t.u-sub[h]));a+=val(vv,n);put(vv,n,am*k);
                    }
                    dd[s*nc+j]+=am*a/p[s];
                }
            }
        }
        std::fill(T.begin(),T.end(),0);
        for(int s=0;s<ns;s++){
            double sum=0;
            for(int j=0;j<nc;j++){
                double& b=dd[s*nc+j];b=kernel[s*nc+j]?cell[j].m*std::exp(pot[dest[s*nc+j]]-b):0.;sum+=b;
            }
            for(int j=0;j<nc;j++){
                double& k=kernel[s*nc+j];k=.65*k+.35*dd[s*nc+j]/sum;T[s*ns+dest[s*nc+j]]+=k;
            }
        }
        }
    }
};

int main(int argc,char** argv){
    if(argc!=11&&argc!=12&&argc!=16)return 2;
    Gibbs x(std::atoi(argv[1]),std::atoi(argv[2]),std::atoi(argv[3]),std::atoi(argv[4]),std::atoi(argv[5]),std::atoi(argv[6]),std::atof(argv[7]));
    x.eval(std::atof(argv[8]),std::atof(argv[9]),std::atof(argv[10]),argc>=12?std::atoi(argv[11]):0);
    if(argc==16){
        int cp=std::atoi(argv[12]),cd=std::atoi(argv[13]),ca=std::atoi(argv[14]),nc=cp+cd*ca;
        if(cp%x.nb||cd%x.nb||cp<1||cd<1||ca<1)return 2;
        std::ofstream o(argv[15]);o<<x.nb<<" "<<x.gap<<" "<<cp<<" "<<cd<<" "<<ca<<" "<<x.nh<<"\n";
        for(int s=0;s<x.ns;s++){
            std::vector<double> p(nc);
            for(int j=0;j<x.nc;j++){
                auto& t=x.cell[j];int id=std::min(cp-1,int(std::cbrt(2*t.u)*cp));
                if(t.paired()){
                    int b=std::min(cd-1,int(3*t.u*cd)),k=(j-x.g)%x.da;
                    id=cp+b*ca+std::min(ca-1,int((k+.5)/x.da*ca));
                }
                p[id]+=x.kernel[s*x.nc+j];
            }
            for(double a:p)o<<static_cast<long long>(a*1e12+.5)<<" ";
            o<<"\n";
        }
    }
}
