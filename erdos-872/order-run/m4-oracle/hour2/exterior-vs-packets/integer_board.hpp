#pragma once

#include <algorithm>
#include <cstdint>
#include <cmath>
#include <span>
#include <stdexcept>
#include <vector>

struct IntegerBoard {
    static constexpr int64_t ticket = 1'000'000'000;
    int n, half, sq, cutoff;
    std::vector<int> spf, owner, d_off, divisors, phase, cap, t_off, tag_slots;
    std::vector<std::vector<int>> bands;
    std::vector<int64_t> base_weight, base_score;

    explicit IntegerBoard(int n)
        : n(n), half(n / 2), sq(int(std::sqrt(n))), cutoff(int(std::pow(n, .79))),
          spf(n + 1), owner(n + 1), d_off(n + 2), phase(n + 1, -1), cap(n + 1),
          t_off(n - half + 1), base_weight(n - half), base_score(n + 1) {
        for (int d = 2; d <= n; ++d) {
            if (!spf[d]) for (int y = d; y <= n; y += d) if (!spf[y]) spf[y] = d;
            for (int y = 2 * d; y <= n; y += d) ++d_off[y + 1];
            if (!owner[d] && int64_t(d) * spf[d] > n)
                for (int y = d; y <= n; y += d) {
                    if (owner[y]) throw std::logic_error("overlapping canonical cones");
                    owner[y] = d;
                }
        }
        for (int x = 0; x <= n; ++x) d_off[x + 1] += d_off[x];
        divisors.resize(d_off.back());
        auto cur = d_off;
        for (int d = 2; d <= n / 2; ++d)
            for (int y = 2 * d; y <= n; y += d) divisors[cur[y]++] = d;
        bands.emplace_back();
        for (int lo = 2; lo <= cutoff;) {
            int hi = std::min(cutoff, lo * 13 / 10);
            while (int64_t(hi) * hi >= int64_t(n) * lo) --hi;
            if (hi < lo) throw std::logic_error("invalid band");
            for (int d = lo; d <= hi; ++d)
                if (owner[d] == d || (!owner[d] && squarefree(d) && exterior_filter(d, lo, hi)))
                    add_slot(d);
            bands.emplace_back();
            lo = hi + 1;
        }
        for (int d = cutoff + 1; d <= n; ++d) if (owner[d] == d) add_slot(d);
        build_tickets();
    }

    void add_slot(int d) {
        phase[d] = int(bands.size()) - 1;
        bands.back().push_back(d);
        cap[d] = 1;
    }

    bool squarefree(int x) const {
        while (x > 1) {
            int p = spf[x];
            x /= p;
            if (x % p == 0) return false;
        }
        return true;
    }

    bool exterior_filter(int d, int lo, int hi) const {
        int64_t l = int64_t(n) * lo * lo, hh = int64_t(hi) * hi;
        auto excluded = [&](int z) {
            int64_t dz = int64_t(d) * z;
            return dz <= n && dz * hh > l;
        };
        if (excluded(1) || excluded(d)) return false;
        for (int z : ds(d)) if (excluded(z)) return false;
        return true;
    }

    std::span<const int> ds(int x) const {
        return std::span(divisors).subspan(d_off[x], d_off[x + 1] - d_off[x]);
    }
    int ix(int t) const { return t - half - 1; }

    std::span<const int> slots(int t) const {
        int x = ix(t);
        return std::span(tag_slots).subspan(t_off[x], t_off[x + 1] - t_off[x]);
    }
    template<class F> void each_upper_multiple(int d, F f) const {
        for (int t = (half / d + 1) * d; t <= n; t += d) f(t);
    }
    template<class Active> int64_t weight(int x, Active active) const {
        double w = ticket;
        for (int d : slots(x)) if (active(d)) w *= double(cap[d]) / (cap[d] + 1);
        return std::llround(w);
    }

    void build_tickets() {
        std::vector<int> counts(bands.size()), only(bands.size()), seen, offers;
        for (int y = 2; y <= n; ++y) {
            auto add = [&](int d) {
                int j = phase[d];
                if (j < 0) return;
                if (counts[j]++ == 0) {
                    seen.push_back(j);
                    only[j] = d;
                }
                offers.push_back(d);
            };
            add(y);
            for (int d : ds(y)) add(d);
            for (int d : offers) {
                int k = counts[phase[d]];
                if (owner[d] == d && k != 1) throw std::logic_error("root band interference");
                cap[d] = std::max(cap[d], k);
            }
            if (y > half) {
                std::sort(seen.begin(), seen.end());
                for (int j : seen) if (counts[j] == 1) tag_slots.push_back(only[j]);
                if (int(tag_slots.size()) == t_off[ix(y)] || tag_slots.back() != owner[y])
                    throw std::logic_error("terminal tag missing its root");
                t_off[ix(y) + 1] = int(tag_slots.size());
            }
            for (int j : seen) counts[j] = 0;
            seen.clear();
            offers.clear();
        }
        for (int x = half + 1; x <= n; ++x) {
            int64_t w = base_weight[ix(x)] = weight(x, [](int) { return true; });
            for (int d : slots(x)) base_score[d] += w;
        }
    }
};
