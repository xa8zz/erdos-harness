#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using I = std::int64_t;
using W = __int128;
constexpr I Q = 10000000000000LL;

std::vector<I> read_array() {
    I n;
    if (std::fread(&n, sizeof n, 1, stdin) != 1) std::abort();
    std::vector<I> a(n);
    if (std::fread(a.data(), sizeof n, n, stdin) != static_cast<size_t>(n)) std::abort();
    return a;
}

I up(W a, W b) { return static_cast<I>((a+b-1)/b); }
I mul(I a, I b) { return up(W(a)*b,Q); }

int main(int argc, char** argv) {
    assert(argc == 2);
    const I m=std::atoll(argv[1]), m2=m*m, m3=m*m*m;
    assert(m>=12 && m<=5000 && m%2==0);
    const auto caps=read_array(), powlo=read_array(), prime=read_array(), base=read_array(),
               ep=read_array(), eta=read_array(), pair=read_array();
    const I n=static_cast<I>(caps.size())-1;
    I val[2]={};
    for (I i=1; i<m/2; ++i) for (I j=1; j<std::min(i,(m-i-1)/2); ++j) {
        I ij=mul(prime[i],prime[j]);
        if (2*(i+j+2)<m) ij=mul(ij,pair[i*j]);
        for (I k=1; k<std::min(j,m-i-j-2); ++k) {
            const I R=m-i-j-k, r=R-3;
            int ph;
            I cap,cdf,tail;
            if (r>=k+1) {
                ph=1; cap=k+1; cdf=caps[std::min(n,n*k/R)];
                tail=ep[static_cast<I>(W(10000)*eta[k]*r/(W(Q)*m))];
            } else if (R<=k) {
                ph=0; cap=R; cdf=Q; tail=Q;
            } else continue;
            if (!cdf) continue;
            tail=std::min(tail,up(W(Q)*m,m+r));
            I h=mul(mul(ij,prime[k]),tail);
            const std::array<I,3> xyz{i,j,k};
            for (I x : {i,j}) if (2*(x+k+2)<m) h=mul(h,pair[x*k]);
            const auto exponential=[&](W numerator, W denominator) {
                I ix=static_cast<I>(numerator/denominator);
                return ep[std::min<I>(ep.size()-1,ix)];
            };
            for (I x:xyz) {
                I share = r;
                if (2*(x+1+cap)>=m) {
                    I theta=m-2*(x+1);
                    if (theta<=0) share=0;
                    else share=std::max<I>(0,r-(2*R/theta)*cap);
                }
                if (share) h=mul(h,std::min(pair[x*share],exponential(W(35600)*x*share,m2)));
            }
            if (r>cap) {
                const I cnt=r/cap, rem=r%cap;
                const I mass=r*r-cnt*cap*cap-rem*rem;
                h=mul(h,exponential(W(17800)*mass,m2));
            }
            if (i>j+k+2 && 2*(i+j+k+3)<m) h=up(W(h)*m3,m3+8*i*j*k);
            for (int t=0;t<3;++t) {
                I x=xyz[t];
                for (int v=t+1;v<3;++v) {
                    I y=xyz[v];
                    if (x>y+1+cap && 2*(x+y+2+cap)<m)
                        h=mul(h,std::min(up(W(Q)*m3,m3+8*x*y*r),exponential(W(76000)*x*y*r,m3)));
                    if (r>cap && x>y+1+2*cap && 2*(x+y+2+2*cap)<m)
                        h=mul(h,exponential(W(118800)*x*y*r*(r-cap),W(m3)*m));
                }
                if (r>cap && x>2*cap && 2*(x+1+2*cap)<m)
                    h=mul(h,exponential(W(38000)*x*r*(r-cap),m3));
                if (r>2*cap && x>3*cap && 2*(x+1+3*cap)<m)
                    h=mul(h,exponential(W(39600)*x*r*(r-cap)*(r-2*cap),W(m3)*m));
            }
            if (i>j+k+2+cap && 2*(i+j+k+3+cap)<m)
                h=mul(h,exponential(W(237600)*i*j*k*r,W(m3)*m));
            const I gain=std::max<I>(0,base[i]-h);
            const I first=static_cast<I>(W(gain)*cdf/Q);
            val[ph]+=static_cast<I>(W(first)*powlo[R]/(W(i+1)*(j+1)*(k+1)*Q));
        }
    }
    std::printf("%lld %lld\n",static_cast<long long>(val[0]),static_cast<long long>(val[1]));
}
