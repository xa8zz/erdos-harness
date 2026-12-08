#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <limits>

using i = int64_t;
using w = __int128;
constexpr i q=10000000, out=q*q;
struct box { i a,b; };
constexpr box pt(i n) { return {n,n}; }
constexpr box one=pt(q), half=pt(q/2), quarter=pt(q/4), eighth=pt(q/8);
constexpr box K=pt(201*q/100), J=pt(135*q/100);
i flo(w n,i d){assert(d>0); return n>=0 ? i(n/d) : -i((-n+d-1)/d);}
i cei(w n,i d){return -flo(-n,d);}
box operator+(box x,box y){return {x.a+y.a,x.b+y.b};}
box operator-(box x,box y){return {x.a-y.b,x.b-y.a};}
box operator*(box x,box y){
    assert(x.a>=0 && y.a>=0);
    return {flo(w(x.a)*y.a,q),cei(w(x.b)*y.b,q)};
}
box operator/(box x,box y){
    assert(x.a>=0 && y.a>0);
    return {flo(w(x.a)*q,y.b),cei(w(x.b)*q,y.a)};
}
box cube(box x){return {i(w(x.a)*x.a*x.a/out),i((w(x.b)*x.b*x.b+out-1)/out)};}
i croot(i a,i b){
    assert(a>0 && b>0);
    w n=w(a)*q*q*q/b;
    uint64_t h=uint64_t(n>>64);
    int bits=h?128-__builtin_clzll(h):64-__builtin_clzll(uint64_t(n));
    i x=i(1)<<((bits+2)/3);
    for(;;){
        i y=(2*x+i(n/(w(x)*x)))/3;
        if(y>=x)break;
        x=y;
    }
    assert(w(x)*x*x*b<=w(a)*q*q*q && w(x+1)*(x+1)*(x+1)*b>w(a)*q*q*q);
    return x;
}
constexpr std::array<i,9> ht{{10825900,10902250,10982300,11055130,10971200,10766880,10514940,10253700,10000000}};
box knotval(i u){
    u=std::clamp(i(u),i(0),q/2);
    constexpr i span=q/16;
    int k=std::min<i>(7,u/span);
    i h=u-i(k)*span;
    w n=w(ht[k])*(span-h)+w(ht[k+1])*h;
    return {flo(n,span),cei(n,span)};
}
box phibox(box u){
    assert(u.a<=u.b);
    box a=knotval(u.a), b=knotval(u.b);
    box f={std::min(a.a,b.a),std::max(a.b,b.b)};
    for(int k=0;k<=8;k++)if(u.a<=k*(q/16) && k*(q/16)<=u.b){
        f.a=std::min(f.a,ht[k]); f.b=std::max(f.b,ht[k]);
    }
    return f;
}
struct sums {i ord=0,mac=0,noi=0,nmi=0,minv=q;};
sums integrate(box u,i dw,i dr,bool trimfloor){
    sums ans;
    for(i left=q/2000;left+dw<=114*q/100;left+=dw){
        box t=cube({left,left+dw}), ut=u*t;
        if(ut.b>199*q/1000)continue;
        if(left+dw<=106*q/100){
            box v=half-quarter*K*t/(one+ut);
            if(v.a>0){
                box d=one+t;
                box dest=half-(half+K*quarter-half*u)*(t/d);
                i root=croot(v.a,d.b);
                i f=phibox(dest).a;
                ans.ord+=i(w(3)*dw*v.a*root*f/out);
                ans.noi++;
                ans.minv=std::min(ans.minv,v.a);
            }
        }
        for(i low=q;low+dr<=5*q;low+=dr){
            box r{low,low+dr};
            if(w(low)*200 < w(201)*(q+2*ut.b) || r.b+ut.b>999*q/200)continue;
            box n=one+r+ut-pt(q/100);
            i fmin=n.a/q,fmax=n.b/q;
            if(fmin<2 || (trimfloor && fmin!=fmax))continue;
            box bot=pt(fmin*q), top=pt(fmax*q);
            box chi{(bot/(one+bot)).a,(top/(one+top)).b};
            box nrm=one+r+ut;
            box d=t+one+half*r;
            box cs=K/nrm, cr=J/(one+ut);
            box v=quarter*chi-eighth*t*(cs+chi*(cs+cr));
            if(v.a<=0)continue;
            box dest=v*nrm/d;
            i f=phibox(dest).a,root=croot(v.a,d.b);
            ans.mac+=i(w(3)*dw*dr*v.a*root*f/(w(out)*r.b));
            ans.nmi++;
            ans.minv=std::min(ans.minv,v.a);
        }
    }
    return ans;
}
int main(int argc,char**argv){
    int zdiv=argc>1?std::atoi(argv[1]):500;
    int rdiv=argc>2?std::atoi(argv[2]):100;
    bool trim=argc>3?std::atoi(argv[3]):false;
    assert(q%zdiv==0 && q%rdiv==0);
    i dw=q/zdiv,dr=q/rdiv,best=2*out,bestrow=-1,allv=q,allord=0,allmac=0;
    std::puts("i,ord_down_E14,macro_down_E14,test_upper_E7,ratio_down_E14,ordinary_cells,macro_cells,min_retention_E7");
    for(int j=0;j<100;j++){
        box u{j*q/200,(j+1)*q/200};
        auto a=integrate(u,dw,dr,trim);
        i fu=phibox(u).b,ratio=i(w(a.ord+a.mac)*q/fu);
        if(ratio<best){best=ratio;bestrow=j;}
        allv=std::min(allv,a.minv); allord+=a.noi;allmac+=a.nmi;
        std::printf("%d,%ld,%ld,%ld,%ld,%ld,%ld,%ld\n",j,a.ord,a.mac,fu,ratio,a.noi,a.nmi,a.minv);
    }
    std::fprintf(stderr,"minimum %ld/%ld at row %ld; min v %ld/%ld; ordinary cells %ld macro %ld\n",best,out,bestrow,allv,q,allord,allmac);
    return !(best>out);
}
