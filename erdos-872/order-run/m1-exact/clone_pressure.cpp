#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>

constexpr int maxk = 10;
using Costs = std::array<double, maxk>;

double optimum(const Costs& x, int n, int i, double budget) {
    if (i + 1 == n) return std::floor(budget / x[i]);
    double rest = 0;
    for (int j = i + 1; j < n; ++j) rest += x[j];
    int cap = int((budget - rest) / x[i]);
    double best = 1;
    for (int a = 1; a <= cap; ++a)
        best = std::max(best, a * optimum(x, n, i + 1, budget - a * x[i]));
    return best;
}

std::pair<double, double> coupon(const Costs& x, int n) {
    double sum = 0, prod = 1;
    for (int j = 0; j < n; ++j) sum += x[j];
    for (int j = 0; j < n; ++j)
        prod *= 1 + std::floor((1 - sum) / (n * x[j]));
    if (n == 1) {
        prod = std::floor(1 / x[0]);
        return {prod / (1 + prod),prod / (1 + prod)};
    }
    if (prod < 1536) {
        prod = optimum(x, n, 0, 1.0);
        return {prod / (1 + prod),prod / (1 + prod)};
    }
    double continuous = 1;
    for (int j = 0; j < n; ++j) continuous *= 1 / (n * x[j]);
    return {prod / (1 + prod),continuous / (1 + continuous)};
}

struct Transfer {
    int grid, depth, size, prefix;
    std::vector<double> us, ends, cheap, dear;
    Transfer(int g, int d) : grid(g), depth(d), size(1), us(g), ends(g + 1) {
        for (int i = 0; i < d; ++i) size *= g;
        prefix = size / g;
        cheap.resize(std::size_t(size) * g);
        dear.resize(cheap.size());
        for (int i = 0; i <= g; ++i) {
            ends[i] = .5 * std::pow(double(i) / g, 8.0 / 3);
            if (i < g) us[i] = .5 * std::pow((i + .5) / g, 8.0 / 3);
        }
        for (int s = 0; s < size; ++s) {
            int mask = s;
            Costs base{};
            double remaining = 1;
            for (int k = 0; k < d; ++k) {
                double u = us[mask % g];
                base[k] = remaining * (1 - u);
                remaining *= u;
                mask /= g;
            }
            for (int i = 0; i < g; ++i) {
                double lo = 1, hi = 1;
                for (int sub = 1; sub < (1 << d); ++sub) {
                    Costs x{};
                    int k = 0;
                    for (int h = 0; h < d; ++h)
                        if ((sub >> h) & 1) x[k++] = us[i] * base[h];
                    auto [a, b] = coupon(x, k);
                    lo *= a; hi *= b;
                }
                cheap[std::size_t(s)*g+i] = lo;
                dear[std::size_t(s)*g+i] = hi;
            }
        }
    }
    double price(double c, bool upper) const {
        std::vector<double> w(grid), old(size, 1), next(size);
        const auto& cf = upper ? dear : cheap;
        for (int j = 0; j < grid; ++j)
            w[j] = (std::pow(ends[j+1],1-c)-std::pow(ends[j],1-c))/((1-c)*(1-us[j]));
        double lo = 0, hi = 0;
        for (int it = 0; it < 50; ++it) {
            lo = 1e10;hi = 0;
            for (int s = 0; s < size; ++s) {
                double y = 0;
                for (int j = 0; j < grid; ++j)
                    y += w[j] * cf[std::size_t(s)*grid+j] * old[j+grid*(s%prefix)];
                next[s] = y;
                lo = std::min(lo,y/old[s]); hi = std::max(hi,y/old[s]);
            }
            if (hi-lo < 1e-10) break;
            double norm = next[0];
            for (double& v:next) v /= norm;
            old.swap(next);
        }
        return (lo + hi)/2;
    }
    double root(bool upper) const {
        double lo = .55, hi = .65;
        if (!(price(lo,upper)<2 && price(hi,upper)>2)) return -1;
        for (int it=0;it<22;++it) {
            double m=(lo+hi)/2;
            if(price(m,upper)>2)hi=m;else lo=m;
        }
        return (lo+hi)/2;
    }
};

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    int g = std::atoi(argv[1]), d = std::atoi(argv[2]);
    if (d < 1 || d > maxk || g < 2 || std::pow(g,d+1) > 5e6) return 2;
    Transfer a(g,d);
    std::cout << std::fixed << std::setprecision(9) << "g=" << g << " L=" << d
              << " approximate pure-clone root " << a.root(true) << " " << a.root(false)
              << " grid rho(.625) " << a.price(.625,false) << " " << a.price(.625,true) << "\n";
}
