#include "../mask.hpp"

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

unsigned product(unsigned p, unsigned q) {
    unsigned result = 0;
    while (p) {
        auto shift = std::countr_zero(p);
        result ^= q << shift;
        p &= p - 1;
    }
    return result;
}

template<class Bits> class Checker {
    struct Result {
        Bits board;
        unsigned char tag = 0, lower = 0, upper = 0;
    };
    int end;
    std::array<Bits, 256> closed{}, divisors{};
    std::vector<int> p_order, s_order;
    std::vector<Result> cache;

public:
    static Bits bit(int n) { return Bits(1) << n; }
    u64 calls = 0;
    Bits board;
    explicit Checker(int degree, int log_cache = 23):
        end(2 << degree), cache(std::size_t(1) << log_cache),
        board((end == int(8 * sizeof(Bits)) ? ~Bits(0) : bit(end) - 1) & ~Bits(3)) {
        for (int p = 2; p < end; ++p) {
            closed[p] |= bit(p);
            for (int q = 2; q < end; ++q) {
                auto r = product(p, q);
                if (r >= unsigned(end)) continue;
                closed[p] |= bit(r);
                closed[r] |= bit(p);
                divisors[r] |= bit(p);
            }
        }
        s_order.resize(end - 2);
        std::iota(s_order.begin(), s_order.end(), 2);
        p_order = s_order;
        std::stable_sort(s_order.begin(), s_order.end(), [&](int a, int b) {
            return count(closed[a]) > count(closed[b]);
        });
        std::array<int, 256> burn{};
        for (int p = 2; p < end; ++p) for (Bits d = divisors[p]; d; d &= d - 1) {
            int score = count(closed[first(d)]);
            burn[p] += score * score;
        }
        std::stable_sort(p_order.begin(), p_order.end(), [&](int a, int b) { return burn[a] > burn[b]; });
    }

    bool at_least(Bits live, bool s, int threshold, int neutral = 0) {
        ++calls;
        for (Bits scan = live; scan; scan &= scan - 1) {
            int p = first(scan);
            if ((closed[p] & live) == bit(p)) { live &= ~bit(p); ++neutral; }
        }
        threshold -= neutral & ~1;
        neutral &= 1;
        if (!live) return threshold <= neutral;
        if (threshold <= neutral + 1) return true;
        if (threshold > count(live) + neutral) return false;
        unsigned char tag = 1 + 2 * s + neutral;
        auto& slot = cache[mix(hash_mask(live) + tag) & (cache.size() - 1)];
        auto match = [&] { return slot.tag == tag && slot.board == live; };
        int floor = neutral + 1, ceil = neutral + count(live);
        if (match()) {
            floor = slot.lower;
            ceil = slot.upper;
        } else {
            Bits covered = 0, last = 0;
            int pack = 0;
            for (auto it = s_order.rbegin(); it != s_order.rend(); ++it) if (live & bit(*it)) {
                Bits c = closed[*it] & live;
                if (!(c & covered)) { covered |= c; ++pack; }
            }
            for (Bits scan = live; scan; scan &= scan - 1) {
                int p = first(scan);
                Bits eligible = last & divisors[p];
                if (eligible) last &= ~bit(first(eligible));
                last |= bit(p);
            }
            floor = neutral + pack;
            ceil = neutral + count(last);
        }
        bool answer = s;
        if (threshold <= floor) answer = true;
        else if (threshold > ceil) answer = false;
        else {
            for (int p : (s ? s_order : p_order)) {
                if (!(live & bit(p)) || (s && (live & divisors[p]))) continue;
                bool child = at_least(live & ~closed[p], !s, threshold - 1, neutral);
                if (child != s) { answer = child; break; }
            }
            if (answer == s && neutral) answer = at_least(live, !s, threshold - 1);
        }
        if (answer) floor = std::max(floor, threshold); else ceil = std::min(ceil, threshold - 1);
        if (match()) { floor = std::max<int>(floor, slot.lower); ceil = std::min<int>(ceil, slot.upper); }
        if (floor > ceil) throw std::logic_error("inconsistent raw interval");
        slot = {live, tag, static_cast<unsigned char>(floor), static_cast<unsigned char>(ceil)};
        return answer;
    }

    bool after_s_opening(int p, int threshold) {
        if (divisors[p]) throw std::invalid_argument("opening is not minimal");
        return at_least(board & ~closed[p], false, threshold - 1);
    }
};

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "linear-seven") {
        Checker<Wide> g(7, 22);
        if (g.after_s_opening(2, 53))
            throw std::logic_error("raw checker disagrees with degree seven linear upper witness");
        std::cout << "7,S,2,53,0," << g.calls << '\n';
        return 0;
    }
    int end = argc == 2 ? std::stoi(argv[1]) : 6;
    if (end < 1 || end > 6) return 2;
    const int expected[7][2] = {{0, 0}, {2, 2}, {4, 3}, {7, 5}, {12, 9}, {21, 16}, {41, 28}};
    for (int m = 1; m <= end; ++m) {
        Checker<u128> g(m, m <= 4 ? 18 : 23);
        for (int s = 0; s < 2; ++s) {
            int v = expected[m][s];
            if (!g.at_least(g.board, s, v) || g.at_least(g.board, s, v + 1))
                throw std::logic_error("raw checker disagrees with claimed root");
            std::cout << m << ',' << (s ? 'S' : 'P') << ',' << v << ',' << g.calls << std::endl;
        }
    }
}
