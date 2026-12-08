#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=int64_t;
using W=__int128;
constexpr I Q=10000000000000LL;
I up(W a,W b){assert(a>=0 && b>0);return I((a+b-1)/b);}
I times(I a,I b){return up(W(a)*b,Q);}

struct Factor {I x;bool head,exact;};
I survival(const Factor* f,int n,int heads,I D) {
    I v=Q;
    W d2=W(D)*D,d3=d2*D;
    for(int i=0;i<n;++i) {
        if(!f[i].x || int(f[i].head)==heads)continue;
        if(f[i].exact) {
            I s=D/f[i].x;
            v=up(W(v)*s,s+1);
        } else v=up(W(v)*D,D+f[i].x);
    }
    for(int i=0;i<n;++i)for(int j=i+1;j<n;++j) {
        if(!f[i].x || !f[j].x)continue;
        if(int(f[i].head)+f[j].head!=heads)
            v=up(W(v)*d2,d2+4*W(f[i].x)*f[j].x);
        for(int k=j+1;k<n;++k) {
            if(!f[k].x || int(f[i].head)+f[j].head+f[k].head==heads)continue;
            v=up(W(v)*d3,d3+27*W(f[i].x)*f[j].x*f[k].x);
        }
    }
    return v;
}

int main(){
    I m,b,comp,high4,cm;std::cin>>m>>b>>comp>>high4>>cm;
    assert(m>=32 && m<=5000 && b>=1 && b<=128 && m%(2*b)==0);
    I d=m*2*b;
    std::vector<I> mass(m/2);
    for(auto& x:mass)std::cin>>x;
    std::vector<I> cap(cm+1),pt(m+1);
    if(cm){for(auto& x:cap)std::cin>>x;for(auto& x:pt)std::cin>>x;}
    std::vector<std::vector<I>> B(b+1,std::vector<I>(b+1));
    for(I v=0;v<=b;++v)B[0][v]=times(comp,high4);
    I plus3=0,save=0;
    if(cm)for(I i=1;i<m/2;++i)for(I j=1;j+1<=i && i+1+2*(j+1)<=m;++j){
        I rh=m-i-j,rl=rh-2;
        I cdf=cap[std::min(cm/2,cm*j/rh)];
        if(!cdf || !rl)continue;
        I t=std::min(2*(j+1),rh);
        std::vector<Factor> f={{2*i,false,true},{2*j,false,true}};
        for(I rest=2*rl;rest>0;rest-=t)f.push_back({std::min(rest,t),false,false});
        I h=survival(f.data(),f.size(),1,2*m);
        if(h>=high4)continue;
        I extra=I(W(high4-h-1)*cdf/Q);
        save+=I(W(extra)*pt[rh]/(W(Q)*(i+1)*(j+1)));
    }
    for(I i=0;i<m/2;++i) {
        I row=1+i*2*b/m;
        I pm=up(W(mass[i])*m,m-i-1);
        for(I v=0;v<=b;++v) {
            Factor f[2];
            if(!v){f[0]={i*b,false,false};f[1]=f[0];}
            else {f[0]={i*(2*b-v),false,true};f[1]={i*(v-1),false,false};}
            B[row][v]+=times(pm,survival(f,2,1,d));
        }
        if(3*i >=m)continue;
        for(I a=1;a<m/2;++a) {
            if(2*(a+1)+(i+1)<m || a+2*i>=m)continue;
            I bb=m-i-a-2;
            if(bb<=0)continue;
            I sm=up(W(mass[i])*m,W(a)*bb);
            for(I v=0;v<=b;++v) {
                Factor f[4]={{a*2*b,true,true},{bb*2*b,true,true},{0,false,false},{0,false,false}};
                if(!v){f[2]={i*b,false,false};f[3]=f[2];}
                else {f[2]={i*(2*b-v),false,true};f[3]={i*(v-1),false,false};}
                I h=survival(f,4,2,d);
                if(h>high4)B[0][v]+=times(sm,h-high4);
            }
        }
        if(4*i >=m)continue;
        for(I a=1;a<m/2;++a){
            for(I bb=1;bb<=std::min(a+1,(m-a)/2);++bb){
                I tl=m-i-a-bb-3,th=tl+3;
                if(tl>bb+1 || th<=i)continue;
                assert(tl>0);
                Factor f[4]={{a,true,true},{bb,true,true},{tl,true,true},{i,false,false}};
                I h=survival(f,4,3,m);
                if(h<=high4)continue;
                I tm=up(W(mass[i])*m,W(a)*bb*tl);
                plus3+=times(tm,h-high4);
            }
        }
    }
    for(I v=0;v<=b;++v){B[0][v]+=plus3-save;assert(B[0][v]>=0);}
    std::cout<<plus3<<" "<<save<<"\n";
    for(const auto& row:B){for(I x:row)std::cout<<x<<" ";std::cout<<"\n";}
}
