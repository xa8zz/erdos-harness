#include "upper_pack.hpp"
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>

constexpr U V=100000000000000;

struct Axis{
    int r;std::array<int,4>n,j;
    void corner(int neg,bool high,std::array<U,4>&av,U&u,std::array<U,4>&tt)const{
        std::array<U,4>l{},h{};
        int b=neg<0?high:!high;
        l[r-1]=Q+U(W(j[r-1]+b)*Q/n[r-1]);h[r-1]=Q+up(W(j[r-1]+b)*Q,n[r-1]);
        for(int k=r-2;k>=0;k--){
            int which=(neg<0||k<neg)?high:!high;U t=j[k]+which;
            l[k]=2*Q+U(W(l[k+1]-Q)*t/n[k]);h[k]=2*Q+up(W(h[k+1]-Q)*t,n[k]);
        }
        U a=Q,z=Q;
        for(int k=0;k<r;k++){
            av[k]=high?up(W(z)*Q,l[k]):U(W(a)*Q/h[k]);
            a=U(W(a)*(l[k]-Q)/l[k]);z=up(W(z)*(h[k]-Q),h[k]);tt[k]=high?h[k]:l[k];
        }
        u=high?z:a;
    }
};

int main(int argc,char**argv){
    if(argc!=7&&argc!=8)return 2;
    std::ifstream tab(argv[1]);int d,nz;tab>>d>>nz;
    std::vector<U>g(5*d+1),f(5*d+1),m(nz);
    for(int i=d;i<=5*d;i++)tab>>g[i]>>f[i];
    for(auto&x:m)tab>>x;
    assert(tab);Axis a{};a.r=std::atoi(argv[2]);assert(a.r==3||a.r==4);
    int r=a.r;U count=1,sub=1;
    for(int k=0;k<r;k++){a.n[k]=std::atoi(argv[3+k]);count*=a.n[k];if(k+1<r)sub*=a.n[k];}
    assert(a.n[r-1]==nz);std::cout<<count<<"\n";
    for(U ii=0;ii<count;ii++){
        U id=ii;for(int k=0;k<r;k++){a.j[k]=id%a.n[k];id/=a.n[k];}
        std::array<U,4>lo{},hi{},tl{},th{},av{},tv{};U ul,uh,z;
        a.corner(-1,false,av,ul,tl);a.corner(-1,true,av,uh,th);
        for(int k=0;k<r;k++){
            a.corner(k,false,av,z,tv);lo[k]=av[k];
            a.corner(k,true,av,z,tv);hi[k]=av[k];
        }
        U mass=up(W(m[a.j[r-1]])*f[W(tl[0])*d/Q],V);
        for(int k=1;k<r-1;k++)mass=up(W(mass)*g[up(W(th[k])*d,Q)],V);
        mass=up(W(mass)*(MS/V),sub);
        int cat=256+(r-3)*32+(8*a.j[r-1]/nz)*4+(2*a.j[r-2]/a.n[r-2])*2+(2*a.j[r-3]/a.n[r-3]);
        if(std::getenv("M1_HIGH_FINE_SHAPES")){
            cat=r*100000+(16*a.j[r-1]/nz)*32+(4*a.j[r-2]/a.n[r-2])*8+(4*a.j[r-3]/a.n[r-3])*2;
            if(r==4)cat+=2*a.j[0]/a.n[0];
        }
        std::cout<<cat<<" "<<ul<<" "<<uh;
        for(int k=0;k<4;k++)std::cout<<" "<<lo[k]<<" "<<hi[k];
        std::cout<<" "<<mass;
        if(argc==8)for(int k=0;k<r;k++)std::cout<<" "<<U(W(Q)*Q/th[k])<<" "<<up(W(Q)*Q,tl[k]);
        if(std::getenv("M1_HIGH_CLIP_LARGEST")){
            U left=U(W(a.j[0])*Q/a.n[0]),right=up(W(a.j[0]+1)*Q,a.n[0]);
            for(U j=0;j<6;j++){
                U l=U(W(12-2*(j+1))*Q*Q/((j+1)*(th[1]-Q)));
                U h=j?up(W(12-2*j)*Q*Q,j*(tl[1]-Q)):Q;
                U x=std::max(left,l),y=std::min(right,h);
                U frac=y>x?std::min(Q,(y-x)*a.n[0]):0;
                std::cout<<" "<<up(W(mass)*frac,Q);
            }
        }
        std::cout<<"\n";
    }
}
