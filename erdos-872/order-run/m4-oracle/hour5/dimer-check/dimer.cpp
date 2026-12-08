#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using I=int64_t;
using U=__int128_t;
constexpr I Q=1000000000,tabn=8192;
I coeff[18],higher[tabn+1];
I up(U a,U b){assert(a>=0 && b>0);return (a+b-1)/b;}
I um(I a,I b){return up(U(a)*b,Q);}
I lowmul(I a,I b){return U(a)*b/Q;}

struct Ch {I x[3],n,k,z;U best=0; I bestH=0;long double score=-1;};
void trial(Ch&s,int j,I rem,U count){
    I x=s.x[j],left=s.n-j;
    I top=std::min<I>(1000000,(rem-(s.k?s.z:0))/x);
    if(top<1)return;
    I center=std::clamp<I>(rem/((left+s.k)*x),1,top);
    I first=std::max<I>(1,center-(left==1?0:1)),last=std::min(top,center+1);
    for(I z=first;z<=last;++z){
        I h=rem-z*x; U b=count*z;
        if(left>1){trial(s,j+1,h,b);continue;}
        if(s.k && (h<s.z || h<=0))continue;
        long double v=static_cast<long double>(b);
        for(int a=0;a<s.k;++a)v*=h;
        if(v>s.score){s.score=v;s.best=b;s.bestH=h;}
    }
}
I survival(I a,I b,I c,I e,I z){
    bool parent=(a!=0),child=(e!=0);
    I atom[4]={};int N=0;
    if(parent){atom[N++]=a;atom[N++]=b;}
    atom[N++]=c;if(child)atom[N++]=e;
    I total=Q,loss=0;
    for(int mask=0;mask<(1<<N);++mask){
        if(parent&&(mask&3)==3)continue;
        Ch f{};f.z=z;I margin=Q-z;
        for(int x=0;x<N;++x)if(mask>>x&1){
            assert(f.n<3);f.x[f.n++]=atom[x];margin-=atom[x];
        }
        if(margin<=0||margin<z)return 0;
        for(int j=1;j<f.n;++j)for(int h=j;h>0 && f.x[h]>f.x[h-1];--h)std::swap(f.x[h],f.x[h-1]);
        I r=up(U(Q)*z,margin);
        loss+=higher[up(U(tabn)*r,Q)];
        if(f.n){
            f.k=0;f.score=-1;f.best=0;trial(f,0,Q,1);
            auto B=std::max<U>(1,f.best);
            total=U(total)*B/(B+1);
        }
        for(int k=1;k<=3;++k){
            I powr=Q;for(int l=0;l<k;++l)powr=um(powr,r);
            I term=um(coeff[k],powr);
            if(f.n){
                f.k=k;f.score=-1;f.best=0;trial(f,0,Q-z,1);
                if(f.best){
                    I rr=up(U(Q)*z,f.bestH),pp=Q;
                    for(int l=0;l<k;++l)pp=um(pp,rr);
                    term=std::min(term,up(U(coeff[k])*pp,U(Q)*f.best));
                }
            }
            loss+=term;
        }
        if(loss>=32*Q)return 0;
    }
    I exp=Q-up(loss,1<<14);
    for(int k=0;k<14;++k)exp=lowmul(exp,exp);
    return lowmul(total,exp);
}
struct slab {I l,h,m;};
struct bounds {I u,al,bl,vl;};
bounds atoms(I l,I h,int theta,int H){
    auto slack=[](I u){return std::min(u,Q-3*u);};
    I am=up(U(Q-l)*H+(theta+1)*slack(l),2*H);
    I blo=up(U(Q-l)*H-theta*slack(l),2*H),bhi=up(U(Q-h)*H-theta*slack(h),2*H);
    return {h,am,std::max(blo,bhi),l};
}
int main(int argc,char**argv){
    int g,m,p,h;std::cin>>g>>m>>p>>h;
    for(int k=1;k<=17;k++)std::cin>>coeff[k];
    for(int i=0;i<=tabn;++i){
        I r=up(U(Q)*i,tabn),v=0;
        for(int k=17;k>=4;--k)v=coeff[k]+um(v,r);
        for(int j=0;j<4;j++)v=um(v,r);
        higher[i]=v;
    }
    std::vector<slab> cells[2];
    for(int j=0;j<2;++j)for(int i=0;i<g*m;++i){
        slab t;std::cin>>t.l>>t.h>>t.m;cells[j].push_back(t);
    }
    int n=g*(1+p);
    std::vector<bounds> dest(n);
    for(int col=0;col<n;++col){
        int j=col%g,rank=col/g;
        I vl=cells[bool(rank)][j*m].l,vh=cells[bool(rank)][(j+1)*m-1].h;
        dest[col]=rank?atoms(vl,vh,rank-1,p):bounds{vh,Q-vl,0,vl};
    }
    std::vector<I> A(size_t(n)*n);
#pragma omp parallel for schedule(dynamic,1)
    for(int row=0;row<n;++row){
        int rank=row/g,j=row%g;
        for(int l=0;l<m;++l){
            slab u=cells[bool(rank)][j*m+l];
            int hcount=rank?h:1;
            for(int c=0;c<hcount;++c){
                bounds head=rank?atoms(u.l,u.h,(rank-1)*h+c,p*h):bounds{u.h,0,0,u.l};
                I mass=0;
                if(rank){
                    I width=std::min(u.l,Q-3*u.h)/(2*p*h);
                    if(width>0)mass=U(u.m)*width*Q/(U(head.al)*head.bl);
                }else mass=U(u.m)*Q/(Q-u.l);
                if(!mass)continue;
                for(int k=0;k<n;++k){
                    auto v=dest[k];
                    I z=um(u.h,v.u),a=um(u.h,v.al),b=um(u.h,v.bl);
                    A[size_t(row)*n+k]+=lowmul(mass,survival(head.al,head.bl,a,b,z));
                }
            }
        }
    }
    std::vector<I> f(n,Q),out(n);
    std::vector<U> dot(n);
    auto multiply=[&](){
        for(int i=0;i<n;++i){
            U sum=0;for(int j=0;j<n;++j)sum+=U(A[size_t(i)*n+j])*f[j];dot[i]=sum;
        }
    };
    for(int t=0;t<35;++t){
        multiply();U biggest=*std::max_element(dot.begin(),dot.end());
        for(int j=0;j<n;++j)f[j]=dot[j]*Q/biggest;
    }
    multiply();I lo=10*Q,where=-1,pos=0;
    if(argc>1){std::ofstream fmat(argv[1],std::ios::binary);fmat.write(reinterpret_cast<char*>(A.data()),A.size()*sizeof(I));}
    for(int j=0;j<n;++j)if(f[j]){
        ++pos;I r=dot[j]/f[j];
        std::cout<<j<<","<<f[j]<<","<<I(dot[j])<<","<<r<<"\n";
        if(r<lo){lo=r;where=j;}
    }
    std::cerr<<"lower "<<lo<<"/"<<Q<<" row "<<where<<" on "<<pos<<"/"<<n<<" states\n";
    return !(lo>2*Q);
}
