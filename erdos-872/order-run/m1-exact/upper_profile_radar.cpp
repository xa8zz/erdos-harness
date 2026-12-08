#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <vector>

struct Head{int r;double u=0,m=0;std::array<double,4>a{};};

struct Opt {
    std::array<double,12> a{};int n;double best;
    double cont(int j,double rem,bool free)const{
        while(j<n&&a[j]*(n-j+free)>rem){rem-=a[j++];}
        if(rem<=0)return 0;
        if(j==n)return free?rem:1;
        double p=rem/(n-j+free),out=free?p:1;
        for(;j<n;j++)out*=p/a[j];
        return out;
    }
    void rec(int j,double rem,double product,bool free){
        if(j==n){best=std::max(best,product*(free?rem:1));return;}
        double other=0;for(int h=j+1;h<n;h++)other+=a[h];
        if(j==n-1){
            if(free){double k=std::max(1.,std::floor(rem/(2*a[j])));for(double z:{k,k+1})best=std::max(best,product*z*(rem-z*a[j]));}
            else best=std::max(best,product*std::floor(rem/a[j]+1.e-10));
            return;
        }
        int lim=std::min(3000,int(std::min(100000.,(rem-other)/a[j]+1.e-10)));
        for(int k=1;k<=lim;k++){
            double z=rem-k*a[j],ub=product*k*cont(j+1,z,free);
            if(ub>best*(1+1.e-7))rec(j+1,z,product*k,free);
            else if(k*a[j]>=rem/(n-j+free))break;
        }
    }
    double get(bool free,double z){
        if(n==0)return 1;
        double ub=cont(0,1,free);
        if(z/ub<1.e-5)return ub;
        best=0;rec(0,1,1,free);return std::max(best,1.e-12);
    }
};

int main(int argc,char**argv){
    if(argc!=6)return 2;
    int scale=std::atoi(argv[2]),maxr=std::atoi(argv[3]),mode=std::atoi(argv[4]);double dc=std::atof(argv[5]);
    std::ifstream in(argv[1]);int nn;in>>nn;std::map<std::array<int,5>,Head>groups;
    for(int i=0;i<nn;i++){
        int cat;double lo,hi,m;in>>cat>>lo>>hi;double u=(lo+hi)/2.e9;std::array<double,4>a{};int r=0;
        for(int j=0;j<4;j++){in>>lo>>hi;if(hi)a[r++]=(lo+hi)/2e9;}in>>m;m=m/1e16*std::pow(u,-dc);
        if(r>maxr)continue;
        std::array<int,5>key{r,0,0,0,0};
        if(r==1)key[1]=int(scale*4*std::cbrt(2*u));
        else if(r==2){key[1]=int(scale*3*u);key[2]=int(4*(a[0]-(1-u)/2)/std::max(1.e-9,std::min(.5,1-2*u)-(1-u)/2));}
        else if(r==3){key[1]=int(.5*scale*4*u);key[2]=int(3*(a[0]-(1-u)/3)/std::max(1.e-9,std::min(.5,1-3*u)-(1-u)/3));key[2]=std::clamp(key[2],0,2);}
        else key[1]=cat;
        auto&h=groups[key];h.r=r;h.m+=m;h.u+=m*u;for(int k=0;k<r;k++)h.a[k]+=m*a[k];
    }
    std::vector<Head>rs;
    for(auto&[k,h]:groups){h.u/=h.m;double sum=0;for(int j=0;j<h.r;j++){h.a[j]/=h.m;sum+=h.a[j];}
        for(int j=0;j<h.r;j++)h.a[j]*=(1-h.u)/sum;
        rs.push_back(h);}
    if(mode>=2){
        int n=rs.size(),q=mode==2?3:6;
        std::map<std::pair<int,int>,int> keys;std::vector<Head>tail;std::vector<int>coarse(n);
        for(int i=0;i<n;i++){auto&h=rs[i];std::pair<int,int>k{h.r,int(q*(h.r+1)*h.u)};
            auto it=keys.find(k);if(it==keys.end()){keys[k]=tail.size();tail.push_back({});}
            auto&t=tail[coarse[i]=keys[k]];t.r=h.r;t.m+=h.m;t.u+=h.m*h.u;
            for(int j=0;j<h.r;j++)t.a[j]+=h.m*h.a[j];}
        for(auto&t:tail){t.u/=t.m;for(int j=0;j<t.r;j++)t.a[j]/=t.m;}
        int nt=tail.size();std::vector<double>mat(std::size_t(n)*n*nt),v(n*nt,1),v2(v.size());Opt op;
        for(int i=0;i<n;i++){auto&f=rs[i];double own=0;
            for(int a=1;a<(1<<f.r)-1;a++){op.n=0;for(int k=0;k<f.r;k++)if((a>>k)&1)op.a[op.n++]=f.a[k];own+=std::log1p(1/op.get(false,1));}
            for(int j=0;j<n;j++){auto&g=rs[j];double local=own;
                for(int a=0;a<(1<<f.r)-1;a++)for(int b=1;b<(1<<g.r);b++){
                    op.n=0;
                    for(int k=0;k<f.r;k++)if((a>>k)&1)op.a[op.n++]=f.a[k];
                    for(int k=0;k<g.r;k++)if((b>>k)&1)op.a[op.n++]=f.u*g.a[k];
                    local+=std::log1p(1/op.get(false,1));
                }
                for(int t=0;t<nt;t++){auto&h=tail[t];double uc=f.u*g.u,z=uc*h.u,loss=local;
                    for(int a=0;a<(1<<f.r)-1;a++)for(int b=0;b<(1<<g.r);b++)for(int cc=0;cc<(1<<h.r);cc++){
                        op.n=0;
                        for(int k=0;k<f.r;k++)if((a>>k)&1)op.a[op.n++]=f.a[k];
                        for(int k=0;k<g.r;k++)if((b>>k)&1)op.a[op.n++]=f.u*g.a[k];
                        for(int k=0;k<h.r;k++)if((cc>>k)&1)op.a[op.n++]=uc*h.a[k];
                        if(cc)loss+=std::log1p(1/op.get(false,1));
                        loss+=std::log1p(z/op.get(true,z));
                    }
                    mat[(std::size_t(i)*n+j)*nt+t]=f.m*std::exp(-loss);
                }
            }
        }
        double norm=0;for(int it=0;it<32;it++){
            for(int j=0;j<n;j++)for(int t=0;t<nt;t++){double w=0;for(int i=0;i<n;i++)w+=mat[(std::size_t(i)*n+j)*nt+t]*v[i*nt+coarse[j]];
                v2[j*nt+t]=w;}
            norm=v2[0];for(auto&z:v2)z/=norm;v.swap(v2);
        }
        std::cout<<std::setprecision(11)<<"nodes "<<n<<" x "<<nt<<" rank "<<maxr<<" two-known singleton-tail midpoint rho "<<norm<<"\n";
        return 0;
    }
    int n=rs.size();std::vector<double>wt(n*n),v(n,1),vv(n);Opt op;
    for(int i=0;i<n;i++){
        auto&h=rs[i];double own=0;
        for(int s=1;s<(1<<h.r)-1;s++){op.n=0;for(int k=0;k<h.r;k++)if((s>>k)&1)op.a[op.n++]=h.a[k];own+=std::log1p(1/op.get(false,1));}
        for(int j=0;j<n;j++){
            auto&g=rs[j];double l=own,z=h.u*g.u;
            for(int s=0;s<(1<<h.r)-1;s++)for(int b=0;b<(1<<g.r);b++){
                op.n=0;for(int k=0;k<h.r;k++)if((s>>k)&1)op.a[op.n++]=h.a[k];
                for(int k=0;k<g.r;k++)if((b>>k)&1)op.a[op.n++]=h.u*g.a[k];
                if(b)l+=std::log1p(1/op.get(false,1));
                if(mode)l+=std::log1p(z/op.get(true,z));
            }
            wt[i*n+j]=g.m*std::exp(-l);
        }
    }
    double norm=0;for(int it=0;it<35;it++){
        for(int i=0;i<n;i++){double s=0;for(int j=0;j<n;j++)s+=v[j]*wt[i*n+j];vv[i]=s;}
        norm=vv[0];for(auto&y:vv)y/=norm;vv.swap(v);
    }
    std::cout<<std::setprecision(11)<<"nodes "<<n<<" rank "<<maxr<<" one-known / tail mode "<<mode<<" midpoint rho "<<norm<<"\n";
}
