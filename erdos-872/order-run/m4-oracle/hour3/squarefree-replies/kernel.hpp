#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <span>
#include <stdexcept>
#include <vector>

struct Kernel {
    static constexpr int64_t unit = 1'000'000;
    int n, B, isolated = 0;
    std::vector<int> label, index, divs, offset, initial_up;
    std::vector<int64_t> coupons, ticket_mass;
    std::vector<double> price;
    std::vector<uint8_t> band;

    Kernel(int n, int B) : n(n), B(B), label(1), index(n + 1) {
        std::vector<int> spf(n + 1), primes;
        for (int x = 2; x <= n; ++x) {
            if (!spf[x]) {
                spf[x] = x;
                primes.push_back(x);
            }
            for (int p : primes) {
                if (p > spf[x] || int64_t(p) * x > n) break;
                spf[p * x] = p;
            }
            int p = spf[x], q = x / p;
            if (p > B && (q == 1 || (index[q] && q % p))) {
                index[x] = int(label.size());
                label.push_back(x);
            }
        }
        int count = int(label.size());
        offset.resize(count + 1);
        initial_up.resize(count);
        coupons.resize(count);
        ticket_mass.resize(count);
        price.resize(count);
        band.resize(count);
        std::vector<int> ds;
        for (int x = 1; x < count; ++x) {
            ds.clear();
            ds.push_back(1);
            double gamma = 1;
            int rank = 0;
            for (int z = label[x]; z > 1;) {
                int p = spf[z], size = int(ds.size());
                z /= p;
                gamma *= ++rank * std::log(p) / std::log(n);
                for (int i = 0; i < size; ++i) ds.push_back(ds[i] * p);
            }
            if (ds.back() != label[x]) throw std::logic_error("factor enumeration");
            ds.pop_back();
            std::sort(ds.begin() + 1, ds.end());
            for (size_t j = 1; j < ds.size(); ++j) {
                int d = index[ds[j]];
                if (!d) throw std::logic_error("divisor outside rough kernel");
                divs.push_back(d);
                ++initial_up[d];
            }
            offset[x + 1] = int(divs.size());
            price[x] = 1 / (1 + std::min(gamma, 1.));
            band[x] = uint8_t(std::log(label[x]) / std::log(1.3));
        }
        std::array<int, 128> one{};
        for (int x = 1; x < count; ++x) if (!initial_up[x]) {
            if (divisors(x).empty()) {
                ++isolated;
                continue;
            }
            for (int d : divisors(x)) {
                int& slot = one[band[d]];
                slot = slot ? -1 : d;
            }
            double w = unit;
            for (int d : divisors(x)) {
                int& slot = one[band[d]];
                if (slot > 0) w *= price[slot];
                slot = 0;
            }
            coupons[x] = std::llround(w);
            for (int d : divisors(x)) ticket_mass[d] += coupons[x];
        }
    }

    std::span<const int> divisors(int x) const {
        return std::span(divs).subspan(offset[x], offset[x + 1] - offset[x]);
    }

    template<class F> void multiples(int x, F add) const {
        int v = label[x];
        if (B >= 3) {
            for (int q = 5, inc = 2, lim = n / v; q <= lim; q += inc, inc = 6 - inc) {
                int y = index[v * q];
                if (y) add(y);
            }
        } else {
            for (int z = 3 * v; z <= n; z += 2 * v) {
                int y = index[z];
                if (y) add(y);
            }
        }
    }
};
