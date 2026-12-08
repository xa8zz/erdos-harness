#include <array>
#include <cmath>

struct LowSketch {
    struct Known {std::array<I,4> a{};int n=0;I sum=0;double hi=1.;};
    struct Term {double w;int r;};
    I D;
    int degree;
    std::vector<Known> ks;
    std::vector<Term> direct[2],packed[2];

    LowSketch(I den,const std::vector<F>& lo,const std::vector<F>& mass,const std::vector<I>& upper,int K=3):D(den),degree(K){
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
            I smallest=D+1,next=D+1;
            int r=0;double v=1.;
            for(int j=0;j<d;++j){
                I z=j<k.n?k.a[j]:h;
                if(z>slack)R-=z;
                else{
                    v*=z;++r;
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
