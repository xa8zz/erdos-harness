#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <vector>

using I = std::int64_t;
using W = __int128_t;
constexpr I Q = 10'000'000'000'000;

I quotient(W a, W b, bool high = true) {
    assert(a >= 0 && b > 0);
    W x = (a + (high ? b-1 : 0))/b;
    assert(x <= std::numeric_limits<I>::max());
    return static_cast<I>(x);
}

I product(I a, I b) { return quotient(W(a)*b, Q); }

std::vector<I> input() {
    I n;
    if (std::fread(&n, 8, 1, stdin) != 1 || n < 1 || n > 50001) std::abort();
    std::vector<I> v(n);
    if (std::fread(v.data(), 8, n, stdin) != static_cast<size_t>(n)) std::abort();
    assert(*std::min_element(v.begin(), v.end()) >= 0);
    return v;
}

std::vector<I> exponentials() {
    std::vector<I> table(22001);
    for (I i = 0; i < static_cast<I>(table.size()); ++i) {
        I a = quotient(W(640000)*Q, 640000+i);
        for (int k = 0; k < 6; ++k) a = product(a,a);
        table[i] = a;
    }
    assert(std::is_sorted(table.rbegin(), table.rend()));
    return table;
}

struct Prefix {
    I m;
    bool rich;
    std::vector<I> caps, power, old, entropy, exp, pair, coupon;
    std::array<I,2> gain{}, cells{}, mass{};

    Prefix(I m_, bool rich_) : m(m_), rich(rich_), caps(input()), power(input()),
        old(input()), entropy(input()), exp(exponentials()), pair(m*m+1), coupon(m/2+1) {
        assert(power.size() == m+1 && old.size() == m/2+1 && entropy.size() == m/2+1);
        const I square = m*m;
        for (I x = 0; x <= square; ++x) pair[x] = quotient(W(Q)*square, square+4*x);
        for (I x = 1; x <= m/2; ++x) {
            const I coins = (m+x-1)/x;
            coupon[x] = quotient(W(coins-1)*Q, coins);
        }
    }

    I negative_exp(W numerator, W denominator) const {
        const I index = quotient(numerator, denominator, false);
        return exp[std::min<I>(index, exp.size()-1)];
    }

    void cell(I a, I b, I k, I ab) {
        const I R = m-a-b-k;
        const I r = R-3;
        const auto n = static_cast<I>(caps.size())-1;
        int phase;
        I cap, f, tail;
        if (R <= k) {
            phase=0; cap=R; f=Q; tail=Q;
        } else if (r >= k+1) {
            phase=1; cap=k+1; f=caps[n*k/R];
            tail=negative_exp(W(10000)*entropy[k]*r, W(Q)*m);
        } else return;
        ++cells[phase];
        if (!f) return;
        const I cube=m*m*m, square=m*m;
        const W fourth=W(cube)*m;
        I price = product(product(ab, coupon[k]), std::min(tail, quotient(W(Q)*m,m+r)));
        const std::array<I,3> xyz{a,b,k};

        for (I x : {a,b}) {
            if (2*(x+k+2) < m) price=product(price,pair[x*k]);
        }
        for (I x : xyz) {
            I eligible = r;
            if (2*(x+1+cap) >= m) {
                const I twice_threshold=m-2*(x+1);
                eligible=rich && twice_threshold>0 ?
                    std::max<I>(0,r-(2*R/twice_threshold)*cap) : 0;
            }
            if (eligible) {
                I factor=pair[x*eligible];
                if (rich) factor=std::min(factor,negative_exp(W(35600)*x*eligible,square));
                price=product(price,factor);
            }
        }
        if (r>cap) {
            I quadratic;
            if (rich) {
                I rem=r%cap;
                quadratic=r*r-(r/cap)*cap*cap-rem*rem;
            } else quadratic=r*(r-cap);
            price=product(price,negative_exp(W(17800)*quadratic,square));
        }
        if (a>b+k+2 && 2*(a+b+k+3)<m)
            price=quotient(W(price)*cube,cube+8*a*b*k);

        for (int i=0; i<3; ++i) {
            I x=xyz[i];
            for (int j=i+1; j<3; ++j) {
                I y=xyz[j];
                if (x>y+1+cap && 2*(x+y+2+cap)<m) {
                    if (rich) {
                        const I normal=quotient(W(Q)*cube,cube+8*x*y*r);
                        price=product(price,std::min(normal,negative_exp(W(76000)*x*y*r,cube)));
                    } else price=quotient(W(price)*cube,cube+8*x*y*r);
                }
                if (rich && r>cap && x>y+1+2*cap && 2*(x+y+2+2*cap)<m)
                    price=product(price,negative_exp(W(118800)*x*y*r*(r-cap),fourth));
            }
            if (rich && r>cap && x>2*cap && 2*(x+1+2*cap)<m)
                price=product(price,negative_exp(W(38000)*x*r*(r-cap),cube));
            if (rich && r>2*cap && x>3*cap && 2*(x+1+3*cap)<m)
                price=product(price,negative_exp(W(39600)*x*r*(r-cap)*(r-2*cap),fourth));
        }
        if (!rich && r>cap) {
            for (I x : xyz)
                if (x>2*cap && 2*(x+1+2*cap)<m)
                    price=product(price,negative_exp(W(38000)*x*r*(r-cap),cube));
        }
        if (rich && a>b+k+2+cap && 2*(a+b+k+3+cap)<m)
            price=product(price,negative_exp(W(237600)*a*b*k*r,fourth));

        const I saving=std::max<I>(0,old[a]-price);
        const W denominator=W(a+1)*(b+1)*(k+1)*Q;
        if (rich)
            gain[phase]+=quotient(W(quotient(W(saving)*f,Q,false))*power[R],denominator,false);
        else {
            const W sf=W(saving)*f;
            const W numerator=(sf/Q)*power[R]+(sf%Q)*power[R]/Q;
            gain[phase]+=quotient(numerator,denominator,false);
            mass[phase]+=quotient(W(f)*power[R],denominator,false);
        }
    }

    void run() {
        for (I a=1; a<m/2; ++a) {
            for (I b=1; b<a && 2*b+2 <= m-a-1; ++b) {
                I ab=product(coupon[a],coupon[b]);
                if (2*(a+b+2)<m) ab=product(ab,pair[a*b]);
                for (I k=1; k<b && a+b+k+2<m; ++k) cell(a,b,k,ab);
            }
        }
        for (auto row : {gain,cells,mass})
            std::printf("%lld %lld\n", static_cast<long long>(row[0]), static_cast<long long>(row[1]));
    }
};

int main(int argc, char** argv) {
    static_assert(sizeof(I)==8);
    if (argc!=3) return 2;
    const I m=std::atoll(argv[1]);
    if (m<12 || m>5000 || m%2) return 2;
    Prefix(m, std::atoi(argv[2])!=0).run();
}
