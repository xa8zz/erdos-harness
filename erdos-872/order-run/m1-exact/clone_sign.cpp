#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <vector>

using U = std::uint64_t;
using Wide = unsigned __int128;
constexpr U S = 1000000000000ULL;

U coupon(U w, U b) {
    return static_cast<U>((Wide(w)*b+b)/(b+1));
}

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    int n = std::atoi(argv[1]), l = std::atoi(argv[2]);
    if (n < 2 || l < 2 || n % l || n > 2048 || l > 128) return 2;
    U den = 8ULL*n*n*l;
    std::vector<U> mass(n), cf(std::size_t(n)*n*l);
    for (auto& x : mass) {
        if (!(std::cin >> x) || x>S) return 3;
    }
    for(int j=0;j<n;++j) for(int k=0;k<l;++k) for(int i=0;i<n;++i) {
        U x=2ULL*l*i*(2*n-j-1), y=U(i)*j*(2*l-k-1);
        U w=mass[i];
        if(x) w=coupon(w,den/x);
        if(y) w=coupon(w,den/y);
        if(x && y) {
            U cap = (den-y)/x;
            U b = 1;
            if(cap < 4000) {
                for(U a=1;a<=cap;++a) b=std::max(b,a*((den-a*x)/y));
            } else {
                b=static_cast<U>(Wide(den)*den/(Wide(4)*x*y));
            }
            w=coupon(w,b);
        }
        cf[(std::size_t(j)*l+k)*n+i]=w;
    }
    std::vector<double> h(n*l,1), out(n*l);
    for(int it=0;it<16;++it) {
        for(int j=0;j<n;++j) for(int k=0;k<l;++k) {
            double v=0;
            for(int i=0;i<n;++i) v+=double(cf[(std::size_t(j)*l+k)*n+i])*h[i*l+j*l/n];
            out[j*l+k]=v;
        }
        double norm=out.front(); for(auto& v:out) v/=norm;
        h.swap(out);
    }
    std::vector<U> witness;
    for(double v:h) witness.push_back(U(std::llround(v*1e8)));
    U bound=0;
    for(int j=0;j<n;++j) for(int k=0;k<l;++k) {
        Wide v=0;
        for(int i=0;i<n;++i) v+=Wide(cf[(std::size_t(j)*l+k)*n+i])*witness[i*l+j*l/n];
        Wide denom=Wide(witness[j*l+k])*S;
        if(!denom) return 3;
        bound=std::max(bound,U((v*1000000000+denom-1)/denom));
    }
    std::cout<<"cells "<<n<<" x "<<l<<"; rigorous two-tail majorant row ratio <= "
             <<bound<<"/1000000000\n";
    return bound < 2000000000 ? 0 : 1;
}
