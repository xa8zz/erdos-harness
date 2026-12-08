#include <array>
#include <cmath>

constexpr int TiltD=2048;
double tabulated_pair(int h,int b){
    int t=h+b;
    if(b<=0||(3*h+b<=TiltD&&12*t<5*TiltD))return 0.;
    double H=double(h)/TiltD,B=double(b)/TiltD,base=4*H*B;
    int den=0;
    for(int n=1;n<=4&&n*h+b<=TiltD;++n)den=std::max(den,n*((TiltD-n*h)/b));
    double integer=1./den,multi=base/(1-(H-B)*(H-B));
    if(12*t>=5*TiltD)multi=base*(32*t>=15*TiltD?1.5:20*t>=9*TiltD?1.4:16*t>=7*TiltD?4./3:7./6);
    int K=(TiltD-2*h)/b-1;
    if(K<=0)return std::min(integer,multi)-0x1p-40;
    const double phis[]={1.025,1.05,1.075,1.10,1.15,1.20,1.25,1.30,1.35};
    double coord=base,load=integer;
    for(double p:phis){
        double c=1.-p+H*(p-1./(p*p));
        if(c>0)coord=std::max(coord,4*H*(B/p+c/(K*p*p)));
    }
    for(int k=1;k<=K;){
        int hi=k<16?k:std::min(K,k+(k/8)-1);
        double v=base;
        for(double p:phis){
            double t=p-(p-1)/(H+k*B),z=t*p*p;
            if(z>1)v=std::max(v,(1-1/z)/hi+base*t/(p*p));
        }
        load=std::min(load,v);k=hi+1;
    }
    return std::min({integer,multi,std::max(coord,load)})-0x1p-40;
}
double tilted_pair(I a,I h,I R,double base){
    if(3*h+a<=R&&12*(h+a)<5*R)return base;
    if(16*h>=7*R)return 1./((R-h)/a);
    int i=int(h*TiltD/R),j=int(a*TiltD/R);
    static std::vector<double> cache((TiltD/2+1)*(TiltD/4+1),-1.);
    assert(i<=TiltD/2&&j<=TiltD/4);
    auto& v=cache[i*(TiltD/4+1)+j];
    if(v<0)v=std::max(0.,tabulated_pair(i,j));
    return std::max(base,v);
}

double integer_pair_price(I a,I h,I R){
    I B=0;
    if(h*80>=R){
        for(I j=1;j*h+a<=R;++j)B=std::max(B,j*((R-j*h)/a));
    }else{
        I j=R/(2*h),left=j*(R-j*h),right=(j+1)*(R-(j+1)*h);
        B=std::max(left,right)/a;
    }
    assert(B>0);
    return 1./B;
}

struct LowSketch {
    struct Known {std::array<I,4> a{};int n=0;I sum=0;double hi=1.;};
    struct Term {double w;int r;};
    I D;
    int degree;
    bool tilt;
    bool integer;
    bool shift;
    std::vector<Known> ks;
    std::vector<Term> direct[2],packed[2];

    LowSketch(I den,const std::vector<F>& lo,const std::vector<F>& mass,const std::vector<I>& upper,int K=3,bool improve=false,bool full=false,bool heavy=false):D(den),degree(K),tilt(improve),integer(full),shift(heavy){
        std::vector<I> exact;
        std::vector<I> hi;
        int at=0;
        for(auto f:lo)if(f.known){
            if(f.x){exact.push_back(f.x);hi.push_back(upper[at]);}
            ++at;
        }
        assert(at==int(upper.size())&&exact.size()<=3);
        for(unsigned mask=0;mask<(1u<<exact.size());++mask){
            Known k;
            for(int j=0;j<int(exact.size());++j)if(mask>>j&1){
                k.a[k.n++]=exact[j];k.sum+=exact[j];k.hi*=double(hi[j])/D;
            }
            ks.push_back(k);
        }
        auto terms=[&](const std::vector<F>& xs,bool all,std::vector<Term>* tab){
            auto add=[&](int n,bool known,double v){
                for(int h=0;h<2;++h){
                    int r=n+h;
                    if(r>=1&&r<=3&&(all||!known))
                        tab[h].push_back({v*(r==1?1.:r==2?4.:27.),r});
                }
            };
            add(0,true,1.);
            for(int j=0;j<int(xs.size());++j)if(xs[j].x){
                double x=double(xs[j].x)/D;bool k=xs[j].known;
                add(1,k,x);
                for(int l=0;l<j;++l)if(xs[l].x){
                    double y=x*(double(xs[l].x)/D);bool q=k&&xs[l].known;
                    add(2,q,y);
                    for(int t=0;t<l;++t)if(xs[t].x)
                        add(3,q&&xs[t].known,y*(double(xs[t].x)/D));
                }
            }
            if(K>3){
                double extra[2]{};
                for(unsigned mask=1;mask<(1u<<xs.size());++mask){
                    int n=__builtin_popcount(mask);
                    if(n+1<4||n>K)continue;
                    bool kn=true;double w=1.;
                    for(int j=0;j<int(xs.size());++j)if(mask>>j&1){kn&=xs[j].known;w*=double(xs[j].x)/D;}
                    if(!all&&kn)continue;
                    for(int h=0;h<2;++h)if(n+h>=4&&n+h<=K){
                        int r=n+h;double v=w;for(int i=0;i<r;++i)v*=r;
                        extra[h]+=v;
                    }
                }
                for(int h=0;h<2;++h)if(extra[h])tab[h].push_back({extra[h],4});
            }
        };
        terms(lo,false,direct);terms(mass,true,packed);
    }

    double price(I h,I hi) const {
        int p=h!=-1;
        double x=p?double(h)/D:1.,y=p?double(hi)/D:1.;
        double da=1.,pa=1.;
        for(auto z:direct[p])da*=1+x*z.w;
        for(auto z:packed[p])pa*=1+x*z.w;
        for(const auto& k:ks){
            int d=k.n+p;if(!d)continue;
            I slack=D-k.sum-(p?h:0),R=D;
            assert(slack>=0);
            I smallest=D+1,next=D+1,largest=0;
            int r=0;double v=1.;
            for(int j=0;j<d;++j){
                I z=j<k.n?k.a[j]:h;
                if(z>slack)R-=z;
                else{
                    v*=z;++r;largest=std::max(largest,z);
                    if(z<smallest){next=smallest;smallest=z;}
                    else next=std::min(next,z);
                }
            }
            double g;
            if(!r)g=1.;
            else if(r==1||smallest+next>slack)g=1./(1+slack/smallest);
            else{
                double f=double(r)/R;
                g=v;for(int j=0;j<r;++j)g*=f;
                if(integer&&r==2)g=std::max(g,integer_pair_price(smallest,next,R));
                else if(tilt&&r==2)g=tilted_pair(smallest,next,R,g);
                else if(shift&&r>=3&&3*largest>R){
                    double z=double(2*r)/(3*(R-largest));
                    double a=(v/largest)*(double(r)/3);
                    for(int j=1;j<r;++j)a*=z;
                    g=std::max(g,a);
                }
            }
            da*=1+g;
            double smooth=d<=degree?k.hi*y:0.;
            for(int j=0;j<d;++j)smooth*=d;
            if(g>smooth)pa*=(1+g)/(1+smooth);
        }
        return 1./std::max(da,pa);
    }
    static I directed(double x){return I(std::ceil(x*(1.+0x1p-34)*Q))+1;}
};
