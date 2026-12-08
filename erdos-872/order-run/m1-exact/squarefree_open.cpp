#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>

using U = std::uint64_t;
using Pair = std::pair<int, int>;
std::vector<int> xs;
std::vector<U> dn, up;
std::unordered_map<U, Pair> table;

Pair solve(U live) {
    if (!live) return {0, 0};
    auto it = table.find(live);
    if (it != table.end()) return it->second;
    U isolated = 0, mmx = 0, mmn = 0;
    for (U h = live; h; h &= h - 1) {
        int i = std::countr_zero(h);
        U b = U{1} << i;
        bool mx = (up[i] & live) == b, mn = (dn[i] & live) == b;
        if (mx) mmx |= b;
        if (mn) mmn |= b;
        if (mx && mn) isolated |= b;
    }
    int count = std::popcount(isolated);
    if (count > 1) {
        if (count & 1) isolated &= isolated - 1;
        auto [a, b] = solve(live & ~isolated);
        return table[live] = {a + count / 2, b + count / 2};
    }
    int a = 0, b = 1000;
    for (U h = mmx; h; h &= h - 1) {
        int i = std::countr_zero(h);
        a = std::max(a, std::popcount(dn[i] & live) + solve(live & ~dn[i]).second);
    }
    for (U h = mmn; h; h &= h - 1) {
        int i = std::countr_zero(h);
        b = std::min(b, solve(live & ~up[i]).first);
    }
    return table[live] = {a, b};
}

int main(int argc, char** argv) {
    int n = argc > 1 ? std::atoi(argv[1]) : 80;
    std::vector<int> primes;
    for (int j = 2; j <= n; ++j) {
        bool free = true, prime = true;
        for (int p : primes) {
            if (!(j % p)) prime = false;
            if (!(j % (p * p))) free = false;
        }
        if (prime) primes.push_back(j);
        if (free) xs.push_back(j);
    }
    if (xs.size() > 63) return 2;
    for (int x : xs) {
        U d = 0, u = 0;
        for (std::size_t j = 0; j < xs.size(); ++j) {
            if (!(x % xs[j])) d |= U{1} << j;
            if (!(xs[j] % x)) u |= U{1} << j;
        }
        dn.push_back(d); up.push_back(u);
    }
    U live = 0;
    for (std::size_t j = 0; j < xs.size(); ++j) {
        live |= U{1} << j;
        auto [pv, sv] = solve(live);
        int pref = 1;
        for (int p : primes) {
            if (pref * p > xs[j]) break;
            pref *= p;
        }
        std::vector<int> opts;
        for (std::size_t i = 0; i <= j; ++i) {
            if ((up[i] & live) == (U{1} << i) &&
                std::popcount(dn[i] & live) + solve(live & ~dn[i]).second == pv) opts.push_back(xs[i]);
        }
        bool good = std::find(opts.begin(), opts.end(), pref) != opts.end();
        std::cout << xs[j] << " " << pv << " " << sv << " " << pref << " "
                  << good << " " << table.size() << " ";
        for (int x : opts) std::cout << x << ";";
        std::cout << std::endl;
        if (!good) break;
        if (table.size() > 4000000) break;
    }
}
