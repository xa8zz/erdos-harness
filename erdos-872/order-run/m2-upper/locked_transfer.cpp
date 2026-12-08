#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using I=int64_t;
using W=__int128;
constexpr I Q=1000000000000LL;
I up(W a,W b){assert(a>=0 && b>0);return I((a+b-1)/b);}
I mul(I a,I b){return up(W(a)*b,Q);}
struct F{I x;bool head,known;};
bool pair_locked_smooth=false;
bool clipped_dimer=false;
bool fast_low=false;
bool inherited_high=false;
I dimer_types=0;
int low_degree=3;
I prime_split=1;
I memory_split=1;
bool tilted_pairs=false;
bool integer_pairs=false;
bool shifted_heavy=false;
#include "quotient_low.hpp"

I offer(I* x,int n,I D) {
    I total=0;
    for(int j=0;j<n;++j)total+=x[j];
    I R=D;int k=0;
    for(int j=0;j<n;++j) {
        if(x[j]>D-total)R-=x[j];
        else x[k++]=x[j];
    }
    if(!k)return Q;
    if(k==1)return Q/(R/x[0]);
    std::sort(x,x+k,std::greater<I>());
    if(pair_locked_smooth){
        if(x[k-1]+x[k-2]>D-total)return Q/(1+(D-total)/x[k-1]);
        I g=Q;for(int j=0;j<k;++j)g=I(W(g)*k*x[j]/R);
        return g;
    }
    if(k>3)return 0;
    int i=0;
    while(i+1<k && x[i]*(k-i)>R)R-=x[i++];
    W a=Q,b=1;
    for(int j=i;j<k;++j){a*=W(k-i)*x[j];b*=R;}
    return I(a/b);
}
I surv(const std::vector<F>& f,int heads,I D) {
    I v=Q;
    int n=f.size();
    for(int i=0;i<n;++i) {
        auto a=f[i];if(!a.x || int(a.head)==heads)continue;
        I s1[]={a.x};
        I g=a.known ? offer(s1,1,D) : I(W(Q)*a.x/D);
        v=up(W(v)*Q,Q+g);
        for(int j=i+1;j<n;++j) {
            auto b=f[j];if(!b.x || int(a.head)+b.head==heads)continue;
            I s2[]={a.x,b.x};
            g=a.known&&b.known ? offer(s2,2,D) : I(W(Q)*4*a.x*b.x/(W(D)*D));
            v=up(W(v)*Q,Q+g);
            for(int k=j+1;k<n;++k) {
                auto c=f[k];if(!c.x || int(a.head)+b.head+c.head==heads)continue;
                I s3[]={a.x,b.x,c.x};
                g=a.known&&b.known&&c.known ? offer(s3,3,D) : I(W(Q)*27*a.x*b.x*c.x/(W(D)*D*D));
                v=up(W(v)*Q,Q+g);
            }
        }
    }
    std::vector<F> known;
    for(auto a:f)if(a.known&&a.x)known.push_back(a);
    for(unsigned mask=0;mask<(1u<<known.size());++mask){
        if(__builtin_popcount(mask)<4)continue;
        I x[10];int e=0,h=0;
        for(int j=0;j<int(known.size());++j)if((mask>>j)&1){x[e++]=known[j].x;h+=known[j].head;}
        if(h==heads)continue;
        I g=offer(x,e,D);
        v=up(W(v)*Q,Q+g);
    }
    return v;
}

int main(int argc,char**argv){
    if(argc>1&&std::string(argv[1])=="--pair-locked-smooth"){
        pair_locked_smooth=true;--argc;++argv;
    }
    if(argc>1&&std::string(argv[1])=="--clip-dimer"){
        clipped_dimer=true;--argc;++argv;
    }
    if(argc>1&&std::string(argv[1])=="--fast-low"){
        assert(pair_locked_smooth);fast_low=true;--argc;++argv;
    }
    if(argc>1&&std::string(argv[1])=="--inherited-high"){
        inherited_high=true;--argc;++argv;
    }
    if(argc>2&&std::string(argv[1])=="--dimer-types"){
        dimer_types=std::stoll(argv[2]);argc-=2;argv+=2;
    }
    if(argc>2&&std::string(argv[1])=="--low-degree"){
        low_degree=std::stoi(argv[2]);assert(low_degree>=3&&low_degree<=8);argc-=2;argv+=2;
    }
    if(argc>2&&std::string(argv[1])=="--prime-split"){
        prime_split=std::stoi(argv[2]);assert(prime_split>=2&&prime_split<=8&&fast_low&&inherited_high);
        argc-=2;argv+=2;
    }
    if(argc>1&&std::string(argv[1])=="--tilted-pairs"){
        tilted_pairs=true;--argc;++argv;
    }
    if(argc>2&&std::string(argv[1])=="--memory-split"){
        memory_split=std::stoi(argv[2]);assert(memory_split>=2&&memory_split<=8&&fast_low&&inherited_high);
        argc-=2;argv+=2;
    }
    if(argc>1&&std::string(argv[1])=="--integer-pairs"){
        integer_pairs=true;--argc;++argv;
    }
    if(argc>1&&std::string(argv[1])=="--shift-heavy"){
        shifted_heavy=true;assert(integer_pairs);--argc;++argv;
    }
    if(argc==2&&std::string(argv[1])=="--low-probe"){
        I D,h,hi;int n,m;
        while(std::cin>>D>>h>>hi>>n>>m){
            std::vector<F> fs(n),pk(m);std::vector<I> kh;
            for(auto& f:fs){
                I u;std::cin>>f.x>>f.known>>u;
                if(f.known)kh.push_back(u);
            }
            for(auto& f:pk)std::cin>>f.x;
            LowSketch k(D,fs,pk,kh,low_degree,tilted_pairs,integer_pairs,shifted_heavy);
            std::cout<<LowSketch::directed(k.price(h,hi))<<"\n";
        }
        return 0;
    }
    if(argc==2&&std::string(argv[1])=="--probe"){
        I d;int n,h;
        while(std::cin>>d>>n>>h){
            std::vector<F> f(n);for(auto& v:f)std::cin>>v.x>>v.head>>v.known;
            std::cout<<surv(f,h,d)<<"\n";
        }
        return 0;
    }
    I m,b,c,cm,h4,mm,hg,db,fg;std::cin>>m>>b>>c>>cm>>h4>>mm>>hg>>db>>fg;
    I dc=dimer_types?dimer_types:c;
    I dx=c+dc*db,grid=std::lcm<I>(4*b*prime_split*memory_split*std::max<I>(mm,1),std::lcm<I>(6*std::max<I>(db,1),std::lcm<I>(2*dc,std::lcm<I>(2*c,8)))),D=m*grid,n=b*(mm+1)+dx;
    assert(D<=150000000||(fast_low&&inherited_high&&D<=1000000000));
    std::vector<I> cmass(c),mass(m/2),masslo(m/2),cap(cm+1),pt(m+1);
    for(auto& x:cmass)std::cin>>x;
    for(auto& x:mass)std::cin>>x;
    for(auto& x:masslo)std::cin>>x;
    for(auto& x:cap)std::cin>>x;
    for(auto& x:pt)std::cin>>x;
    std::vector<I> sublo,subhi;
    if(clipped_dimer){
        sublo.resize(2*m);subhi.resize(2*m);
        for(auto& x:sublo)std::cin>>x;
        for(auto& x:subhi)std::cin>>x;
    }
    std::vector<I> fixed_high(c);
    if(inherited_high)for(auto& v:fixed_high)std::cin>>v;
    std::vector<I> split_mass;
    if(prime_split>1){
        split_mass.resize(prime_split*b);
        for(auto& v:split_mass)std::cin>>v;
    }
    std::vector<I> memory_mass;
    if(memory_split>1){
        memory_mass.resize(b*mm*memory_split);
        for(auto& v:memory_mass)std::cin>>v;
    }
    auto dimer_weight=[&](I i,I a){
        I bb=m-i-a-2;
        auto width=[&](I v){
            return std::max<I>(0,std::min({12*(a+1),6*m,12*m-4*v})-std::max(12*a,6*m-v));
        };
        I lo=0,hi=0;
        for(I d=6*i;d<6*i+6&&d<2*m;++d){
            I w=width(d),z=width(d+1);
            hi+=subhi[d]*std::max(w,z);
            lo+=sublo[d]*std::min(w,z);
        }
        I den=2*a>=m-i?4*a*(m-i-a):(m-i)*(m-i);
        return std::pair<I,I>{I(W(lo)*4*m/(W(12)*den)),up(W(hi)*m,W(12)*(a+1)*bb)};
    };
    std::vector<std::vector<I>> mat(n,std::vector<I>(n));
    std::vector<bool> possible(n,true);
    if(fast_low&&clipped_dimer)for(I j=c;j<dx;++j){
        I ia=(j-c)/db,ib=(j-c)%db;
        I vl=ib*grid/(3*db),vh=(ib+1)*grid/(3*db);
        possible[j]=std::max(ia*grid/(2*dc),(grid-vh)/2)<=std::min({(ia+1)*grid/(2*dc),grid/2,grid-2*vl});
    }
    std::vector<I> save(c),save3(c),s3(c);
    std::vector<I> prefix(hg*hg,h4);
    std::vector<I> low2(fg*fg,h4),low3(fg*fg*fg,h4),save4(c);
    if(db&&!inherited_high)for(I i=0;3*(i+1)<=m;++i)for(I a=1;a<m/2;++a){
        if(clipped_dimer){
            if(2*(a+1)+i+1<m||a+2*i>=m)continue;
            cmass[a*2*c/m]-=dimer_weight(i,a).first;
        }else{
            if(2*a+i<m || (a+1)+2*(i+1)>m)continue;
            cmass[a*2*c/m]-=I(W(masslo[i])*m/(W(a+1)*(m-i-a)));
        }
    }
    for(I j=0;j<c;++j){assert(cmass[j]>=0);for(auto& v:mat[j])v=inherited_high?fixed_high[j]:mul(cmass[j],h4);}
    auto child=[&](std::vector<F>& f,I u,I col,I split=1,I sub=0,I ms=1,I mi=0) {
        if(col>=dx) {
            I j=((col-dx)/(mm+1))*split+sub,g=(col-dx)%(mm+1),den=2*b*split;
            I nm=mm*ms;if(g)g=(g-1)*ms+mi+1;
            f.push_back({u*(den-j-1)*grid/den,false,true});
            I r=u*j*grid/den;
            if(!mm)f.push_back({r,false,false});
            else if(!g){f.push_back({r/2,false,false});f.push_back({r/2,false,false});}
            else{f.push_back({r*(2*nm-g)/(2*nm),false,true});f.push_back({r*(g-1)/(2*nm),false,false});}
        } else if(col>=c) {
            I ia=(col-c)/db,ib=(col-c)%db;
            I vl=ib*grid/(3*db),vh=(ib+1)*grid/(3*db);
            I al=std::max(ia*grid/(2*dc),(grid-vh)/2);
            I ah=std::min({(ia+1)*grid/(2*dc),grid/2,grid-2*vl});
            if(ah<al){return;}
            f.push_back({u*al,false,true});f.push_back({u*(grid-vh-ah),false,true});
            f.push_back({u*vl,false,false});
        } else {
            I den=2*c;
            f.push_back({u*col*grid/den,false,true});
            I rem=u*(den-col-1)*grid/den;
            I cap=u*(col+1)*grid/den;
            if(db)cap=std::min(cap,up(u*(den-col)*grid,2*den));
            I z=std::max(cap,up(u*grid,8));
            while(rem>0){I v=std::min(rem,z);f.push_back({v,false,false});rem-=v;}
        }
    };
    auto packed_child=[&](std::vector<F>& fs,std::vector<I>& hi,I u,I col,I split=1,I sub=0,I ms=1,I mi=0) {
        I U=u*grid,V=u+1;
        if(col>=dx) {
            I j=((col-dx)/(mm+1))*split+sub,g=(col-dx)%(mm+1),den=2*b*split;
            I nm=mm*ms;if(g)g=(g-1)*ms+mi+1;
            fs.push_back({U*(den-j)/den,false,false});
            hi.push_back(V*(den-j)*grid/den);
            I r=U*j/den;
            if(!mm)fs.push_back({r,false,false});
            else if(!g){fs.push_back({r/2,false,false});fs.push_back({r-r/2,false,false});}
            else{
                fs.push_back({r*(2*nm-g+1)/(2*nm),false,false});
                fs.push_back({r*(g-1)/(2*nm),false,false});
                hi.push_back(V*(j+1)*(2*nm-g+1)*grid/(den*2*nm));
            }
        } else if(col>=c) {
            I ia=(col-c)/db,ib=(col-c)%db;
            I vl=ib*grid/(3*db),vh=(ib+1)*grid/(3*db);
            I al=std::max(ia*grid/(2*dc),(grid-vh)/2);
            I ah=std::min({(ia+1)*grid/(2*dc),grid/2,grid-2*vl});
            if(ah<al)return;
            fs.push_back({u*ah,false,false});fs.push_back({u*(grid-vl-ah),false,false});
            fs.push_back({u*vl,false,false});
            hi.push_back(V*ah);hi.push_back(V*(grid-vl-al));
        } else {
            I den=2*c;
            fs.push_back({U*(col+1)/den,false,false});
            hi.push_back(V*(col+1)*grid/den);
            I rem=U*(den-col-1)/den;
            I z=U*(col+1)/den;
            if(db)z=std::min(z,up(U*(den-col),2*den));
            z=std::max(z,up(U,8));
            while(rem>0){I v=std::min(rem,z);fs.push_back({v,false,false});rem-=v;}
        }
    };
    auto price=[&](std::vector<F> fs,std::vector<I> hi,I u,I col,int heads) {
        auto smooth=fs;
        for(auto& f:smooth)f.known=false;
        child(fs,u,col);
        packed_child(smooth,hi,u,col);
        I v=surv(smooth,heads,D),direct=surv(fs,heads,D);
        std::vector<F> exact;for(auto f:fs)if(f.known)exact.push_back(f);
        assert(exact.size()==hi.size());
        for(unsigned mask=1;mask<(1u<<hi.size());++mask){
            I x[6];int n0=0,h=0;W a0=Q,b0=1;
            for(int j=0;j<int(hi.size());++j)if((mask>>j)&1){
                x[n0++]=exact[j].x;h+=exact[j].head;
                if(__builtin_popcount(mask)<=3){a0*=W(__builtin_popcount(mask))*hi[j];b0*=D;}
            }
            if(h==heads || *std::min_element(x,x+n0)==0)continue;
            I old=n0<=3?up(a0,b0):0,g=offer(x,n0,D);
            if(g>old)v=up(W(v)*(Q+old),Q+g);
        }
        return std::min(v,direct);
    };
    if(!inherited_high)for(I i=1;i<m/2;++i)for(I j=1;j+1<=i && i+2*j+3<=m;++j) {
        I rh=m-i-j,rl=rh-2,z=std::min(2*(j+1),rh);
        I cdf=cap[std::min(cm/2,cm*j/rh)];
        if(!cdf||!rl)continue;
        I row=i*2*c/m;
        std::vector<F> fs={{2*i,false,true},{2*j,false,true}};
        for(I rem=2*rl;rem>0;rem-=z)fs.push_back({std::min(rem,z),false,false});
        I h=surv(fs,1,2*m);
        if(h>=h4)continue;
        if(hg) {
            auto& z0=prefix[(i*hg/m)*hg+j*hg/m];
            z0=std::min(z0,h);
        }
        if(fg) {
            auto& z0=low2[(i*fg/m)*fg+j*fg/m];
            z0=std::min(z0,h);
        }
        I extra=I(W(h4-h-1)*cdf/Q);
        save[row]+=I(W(extra)*pt[rh]/(W(Q)*(i+1)*(j+1)));
    }
    if(!inherited_high)for(I i=1;i<hg/2;++i)for(I j=1;j+1<=i&&i+2*j+3<=hg;++j)
        for(I k=1;k+1<=j&&i+j+2*k+4<=hg;++k) {
            I rh=hg-i-j-k,rl=rh-3;
            if(rl<=0)continue;
            I h0=prefix[i*hg+j];
            std::vector<F> fs={{2*i,false,true},{2*j,false,true},{2*k,false,true}};
            I capA=2*(k+1),capB=std::min(capA,rh);
            auto price=[&](I z){
                auto tmp=fs;
                for(I rem=2*rl;rem>0;rem-=z)tmp.push_back({std::min(rem,z),false,false});
                return std::min(h0,surv(tmp,1,2*hg));
            };
            I va=price(capA),vb=std::min(va,price(capB));
            if(fg){
                auto& zz=low3[((i*fg/hg)*fg+j*fg/hg)*fg+k*fg/hg];
                zz=std::min(zz,vb);
            }
            I ca=cap[std::min(cm,cm*k/rh)],cb=cap[std::min(cm/2,cm*k/rh)];
            W den=W(Q)*(i+1)*(j+1)*(k+1);
            I exa=I(W(std::max<I>(0,h0-va-1))*ca/Q);
            I exb=I(W(std::max<I>(0,va-vb-1))*cb/Q);
            save3[i*2*c/hg]+=I(W(exa+exb)*pt[rh*(m/hg)]/den);
        }
    if(!inherited_high)for(I i=1;i<fg/2;++i)for(I j=1;j+1<=i&&i+2*j+3<=fg;++j)
        for(I k=1;k+1<=j&&i+j+2*k+4<=fg;++k)
            for(I l=1;l+1<=k&&i+j+k+2*l+5<=fg;++l){
                I rh=fg-i-j-k-l,rl=rh-4;
                I h0=std::min(low2[i*fg+j],low3[(i*fg+j)*fg+k]);
                std::vector<F> fs={{2*i,false,true},{2*j,false,true},{2*k,false,true},{2*l,false,true}};
                auto value=[&](I z){
                    auto tmp=fs;
                    for(I rem=2*rl;rem>0;rem-=z)tmp.push_back({std::min(rem,z),false,false});
                    return std::min(h0,surv(tmp,1,2*fg));
                };
                I v1=value(2*(l+1)),v2=std::min(v1,value(std::min(rh,2*(l+1))));
                I ca=cap[std::min(cm,cm*l/rh)],cb=cap[std::min(cm/2,cm*l/rh)];
                I exa=I(W(std::max<I>(0,h0-v1-1))*ca/Q);
                I exb=I(W(std::max<I>(0,v1-v2-1))*cb/Q);
                save4[i*2*c/fg]+=I(W(exa+exb)*pt[rh*(m/fg)]/(W(Q)*(i+1)*(j+1)*(k+1)*(l+1)));
            }
    for(I i=0;i<m/2;++i) {
        I pm=up(W(mass[i])*m,m-i-1);
        struct Cell{I a,bb,row,weight;};
        std::vector<Cell> low_cells;
        if(fast_low&&3*i<m){
            I amin=std::max<I>(1,(m-i-2)/2),amax=std::min(m/2-1,m-2*i-1);
            for(I a=amin;a<=amax;++a){
                if(2*(a+1)+i+1<m)continue;
                I bb=m-i-a-2;
                if(bb<=0)continue;
                I am=clipped_dimer?dimer_weight(i,a).second:up(W(mass[i])*m,W(a)*bb);
                I row=db?c+(a*2*dc/m)*db+i*3*db/m:a*2*c/m;
                if(am)low_cells.push_back({a,bb,row,am});
            }
        }
#ifdef _OPENMP
#pragma omp parallel for schedule(static) if(fast_low&&integer_pairs&&!tilted_pairs)
#endif
        for(I j=0;j<n;++j) {
            if(!possible[j])continue;
            I cat=mm&&j>=dx?1+((j-dx)/(mm+1))*mm/b:0;
            I row=dx+(i*2*b/m)*(mm+1)+cat;
            if(!fast_low){mat[row][j]+=mul(pm,price({}, {}, i, j, 1));continue;}
            I msub=j>=dx&&(j-dx)%(mm+1)?memory_split:1;
            if((prime_split>1||msub>1)&&j>=dx){
                std::vector<LowSketch> ks;double q0[64],pp[64];I p[8],pw[8],rem=Q,remw=Q;
                for(int w=0;w<msub;++w)for(int l=0;l<prime_split;++l){
                    std::vector<F> lo,pk;std::vector<I> hi;
                    child(lo,i,j,prime_split,l,msub,w);packed_child(pk,hi,i,j,prime_split,l,msub,w);
                    ks.emplace_back(D,lo,pk,hi,low_degree,tilted_pairs,integer_pairs,shifted_heavy);
                    q0[w*prime_split+l]=ks.back().price(-1,0);
                }
                I ji=(j-dx)/(mm+1),gi=(j-dx)%(mm+1);
                for(int l=0;l<prime_split;++l){p[l]=prime_split>1?split_mass[ji*prime_split+l]:Q;rem-=p[l];}
                for(int w=0;w<msub;++w){pw[w]=msub>1?memory_mass[(ji*mm+gi-1)*msub+w]:Q;remw-=pw[w];}
                assert(rem>=0&&remw>=0);
                auto mixture=[&](const double* ps){
                    double wv[8];
                    for(int w=0;w<msub;++w){
                        const double* zs=ps+w*prime_split;
                        double v=rem*(*std::max_element(zs,zs+prime_split));
                        for(int l=0;l<prime_split;++l)v+=p[l]*zs[l];wv[w]=v/Q;
                    }
                    double z=remw*(*std::max_element(wv,wv+msub));
                    for(int w=0;w<msub;++w)z+=pw[w]*wv[w];
                    return LowSketch::directed(z/Q);
                };
                mat[row][j]+=mul(pm,mixture(q0));
                for(auto [a,bb,rr,am]:low_cells){
                    for(int l=0;l<prime_split*msub;++l)
                        pp[l]=q0[l]*ks[l].price(a*grid,(a+1)*grid)*ks[l].price(bb*grid,(bb+2)*grid);
                    I h=mixture(pp);
                    if(db)mat[rr][j]+=mul(am,h);
                    else if(h>h4)mat[rr][j]+=mul(am,h-h4);
                }
                continue;
            }
            std::vector<F> lo,pk;std::vector<I> hi;
            child(lo,i,j);packed_child(pk,hi,i,j);
            LowSketch sk(D,lo,pk,hi,low_degree,tilted_pairs,integer_pairs,shifted_heavy);
            double q=sk.price(-1,0);
            mat[row][j]+=mul(pm,LowSketch::directed(q));
            for(auto [a,bb,rr,am]:low_cells){
                double p=q*sk.price(a*grid,(a+1)*grid)*sk.price(bb*grid,(bb+2)*grid);
                I h=LowSketch::directed(p);
                if(db)mat[rr][j]+=mul(am,h);
                else if(h>h4)mat[rr][j]+=mul(am,h-h4);
            }
        }
        if(3*i>=m)continue;
        if(!fast_low)for(I a=1;a<m/2;++a) {
            if(2*(a+1)+i+1<m || a+2*i>=m)continue;
            I bb=m-i-a-2;
            if(bb<=0)continue;
            I am=clipped_dimer?dimer_weight(i,a).second:up(W(mass[i])*m,W(a)*bb);
            if(!am)continue;
            for(I j=0;j<n;++j) {
                std::vector<F> fs={{a*grid,true,true},{bb*grid,true,true}};
                I h=price(fs, {(a+1)*grid,(bb+2)*grid}, i, j, 2);
                if(db)mat[c+(a*2*dc/m)*db+i*3*db/m][j]+=mul(am,h);
                else if(h>h4)mat[a*2*c/m][j]+=mul(am,h-h4);
            }
        }
        if(inherited_high||4*i>=m)continue;
        for(I a=1;a<m/2;++a)for(I j=1;j<=std::min(a+1,(m-a)/2);++j) {
            I tl=m-i-a-j-3,th=tl+3;
            if(tl>j+1||th<=i)continue;
            assert(tl>0);
            std::vector<F> fs={{a,true,true},{j,true,true},{tl,true,true},{i,false,false}};
            I h=surv(fs,3,m);
            if(h<=h4)continue;
            I am=up(W(mass[i])*m,W(a)*j*tl);
            s3[a*2*c/m]+=mul(am,h-h4);
        }
    }
    for(I i=0;i<c;++i)for(auto& v:mat[i]){v+=s3[i]-save[i]-save3[i]-save4[i];assert(v>=0);}
    std::cerr<<"extra third-prefix credit ";I sv=0;for(auto z:save3)sv+=z;std::cerr<<sv<<"\n";
    std::cerr<<"extra fourth-prefix credit ";sv=0;for(auto z:save4)sv+=z;std::cerr<<sv<<"\n";
    for(auto& row:mat){for(auto x:row)std::cout<<x<<" ";std::cout<<"\n";}
}
