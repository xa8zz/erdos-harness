#include "mask.hpp"

#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <functional>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

int deg(unsigned x) { return std::bit_width(x) - 1; }
unsigned mul(unsigned a, unsigned b) {
    unsigned q = 0;
    for (; b; a <<= 1, b >>= 1) if (b & 1) q ^= a;
    return q;
}
unsigned rem(unsigned a, unsigned b) {
    while (a && deg(a) >= deg(b)) a ^= b << (deg(a) - deg(b));
    return a;
}
unsigned quotient(unsigned a, unsigned b) {
    unsigned q = 0;
    while (a && deg(a) >= deg(b)) {
        int k = deg(a) - deg(b);
        q |= 1u << k;
        a ^= b << k;
    }
    if (a) throw std::logic_error("non-exact polynomial quotient");
    return q;
}

struct Term {
    unsigned polynomial;
    int degree;
    unsigned orbit;
};
struct Group {
    int start, width, copies;
};
struct Board {
    std::vector<Term> v;
    std::vector<Group> groups;
    std::vector<unsigned> isolates;
    std::vector<std::pair<unsigned, unsigned>> swaps;
    int n, core;
    explicit Board(int m) {
        std::vector<unsigned> primes;
        for (unsigned x = 2; x < (2u << m); ++x) {
            bool prime = true;
            for (unsigned q : primes) {
                if (2 * deg(q) > deg(x)) break;
                if (!rem(x, q)) { prime = false; break; }
            }
            if (prime) primes.push_back(x);
        }
#ifndef POLY_NO_SWAPS
        for (int d = 1; d <= m / 2; ++d) {
            std::vector<unsigned> q;
            for (auto p : primes) if (deg(p) == d) q.push_back(p);
            if (q.size() == 2) swaps.emplace_back(q[0], q[1]);
        }
#endif
        auto orbit = [&](unsigned x) {
            std::array<std::vector<int>, 8> factors;
            for (auto p : primes) {
                if (x == 1) break;
                int exp = 0;
                while (!rem(x, p)) {
                    x = quotient(x, p);
                    ++exp;
                }
                if (exp) factors[deg(p)].push_back(exp);
            }
            unsigned ans = 0;
            for (int d = 1; d <= m; ++d) {
                std::sort(factors[d].begin(), factors[d].end());
                for (auto e : factors[d]) ans = (ans << 6) | unsigned(7 * (d - 1) + (e - 1));
            }
            return ans | (1u << (6 * std::accumulate(factors.begin(), factors.end(), 0,
                [](int s, const auto& f) { return s + int(f.size()); })));
        };
        for (unsigned p = 2; p < (2u << m); ++p) {
            bool high = false;
            for (auto q : primes) if (2 * deg(q) > m && !rem(p, q)) { high = true; break; }
            if (!high) v.push_back({p, deg(p), orbit(p)});
        }
        core = v.size();
        for (int d = m / 2 + 1; d < m; ++d) {
            Group g{int(v.size()), (2 << (m - d)) - 1, 0};
            for (auto p : primes) if (deg(p) == d) {
                ++g.copies;
                for (unsigned a = 1; a < (2u << (m - d)); ++a)
                    v.push_back({mul(p, a), deg(p) + deg(a), orbit(mul(p, a))});
            }
            if (g.copies) groups.push_back(g);
        }
        for (auto p : primes) if (deg(p) == m) isolates.push_back(p);
        n = v.size();
        std::vector<unsigned> vertices = isolates;
        for (const auto& t : v) vertices.push_back(t.polynomial);
        std::sort(vertices.begin(), vertices.end());
        if (vertices.size() != (2u << m) - 2) throw std::logic_error("board count");
        for (unsigned i = 0; i < vertices.size(); ++i)
            if (vertices[i] != i + 2) throw std::logic_error("board partition");
    }
};

template<class Mask> struct Solver : Board {
    struct Entry {
        Mask m;
        u64 stars;
        short lo, hi;
        unsigned char flags = 0;
    };
    using Board::Board;
    std::array<Mask, 256> bit{}, nb{}, chain{}, down{};
    std::array<Mask, 8> degree_masks{};
    std::vector<int> order_p, order_s, order_pack;
    std::vector<Entry> table;
    std::vector<std::vector<std::array<Mask, 256>>> core_images;
    std::vector<std::vector<std::vector<unsigned>>> fiber_images;
    std::array<u64, 2> bounds{}, hits{};
    u64 nodes = 0;
    Mask all, core_mask;
    explicit Solver(int m, int lg): Board(m), table(std::size_t(1) << lg) {
        for (int i = 0; i < n; ++i) bit[i] = Mask(1) << i;
        all = (Mask(1) << n) - 1;
        core_mask = (Mask(1) << core) - 1;
        auto odd = [](unsigned p) {
            while (!(p & 1)) p >>= 1;
            return p;
        };
        for (int i = 0; i < n; ++i) for (int j = 0; j < n; ++j) {
            auto p = v[i].polynomial, q = v[j].polynomial;
            if (!rem(p, q) || !rem(q, p)) nb[i] |= bit[j];
            if (p != q && !rem(p, q)) down[i] |= bit[j];
            if (odd(p) == odd(q)) chain[i] |= bit[j];
        }
        for (int i = 0; i < n; ++i) degree_masks[v[i].degree] |= bit[i];
        order_s.resize(n);
        std::iota(order_s.begin(), order_s.end(), 0);
        order_p = order_s;
        std::vector<int> score(n);
        for (int i = 0; i < n; ++i) {
            for (auto x = nb[i] & ~bit[i]; x; x &= x - 1) {
                int j = first(x), d = count(nb[j]);
                if (v[j].degree < v[i].degree) score[i] += d * d;
            }
        }
        std::stable_sort(order_p.begin(), order_p.end(), [&](int i, int j) { return score[i] > score[j]; });
        std::stable_sort(order_s.begin(), order_s.end(), [&](int i, int j) { return count(nb[i]) > count(nb[j]); });
        order_pack.assign(order_s.rbegin(), order_s.rend());
        auto image = [&](unsigned q, int sym) {
            unsigned result = 1;
            for (unsigned k = 0; k < swaps.size(); ++k) if ((sym >> k) & 1) {
                auto [a, b] = swaps[k];
                while (!rem(q, a)) { q = quotient(q, a); result = mul(result, b); }
                while (!rem(q, b)) { q = quotient(q, b); result = mul(result, a); }
            }
            return mul(q, result);
        };
        core_images.resize(1u << swaps.size());
        fiber_images.resize(core_images.size());
        for (unsigned sym = 1; sym < core_images.size(); ++sym) {
            core_images[sym].resize((core + 7) / 8);
            for (int i = 0; i < core; ++i) {
                unsigned f = image(v[i].polynomial, sym);
                auto it = std::find_if(v.begin(), v.begin() + core, [f](auto t) { return t.polynomial == f; });
                if (it == v.begin() + core) throw std::logic_error("invalid core relabelling");
                core_images[sym][i / 8][1u << (i % 8)] = bit[it - v.begin()];
            }
            for (auto& chunk : core_images[sym]) for (unsigned x = 1; x < 256; ++x)
                if (!std::has_single_bit(x)) chunk[x] = chunk[x & (x - 1)] | chunk[x & -x];
            for (const auto& group : groups) {
                std::vector<unsigned> lookup(1u << group.width);
                for (int j = 0; j < group.width; ++j) lookup[1u << j] = 1u << (image(j + 1, sym) - 1);
                for (unsigned x = 1; x < lookup.size(); ++x)
                    if (!std::has_single_bit(x)) lookup[x] = lookup[x & (x - 1)] | lookup[x & -x];
                fiber_images[sym].push_back(std::move(lookup));
            }
        }
    }
    std::pair<Mask, Mask> sorted_fibers(Mask m, Mask key, unsigned sym) const {
        Mask reps = key;
        for (unsigned ind = 0; ind < groups.size(); ++ind) {
            const auto& g = groups[ind];
            unsigned pats[64], amt = 0;
            for (int j = 0; j < g.copies; ++j) {
                unsigned a = unsigned(m >> (g.start + j * g.width)) & ((1u << g.width) - 1);
                if (!a) continue;
                if (sym) a = fiber_images[sym][ind][a];
                unsigned i = amt++;
                while (i && pats[i - 1] < a) { pats[i] = pats[i - 1]; --i; }
                pats[i] = a;
            }
            for (unsigned j = 0; j < amt; ++j) {
                Mask a = Mask(pats[j]) << (g.start + j * g.width);
                key |= a;
                if (!j || pats[j] != pats[j - 1]) reps |= a;
            }
        }
        return {key, reps};
    }
    std::pair<Mask, Mask> canonical(Mask m) const {
        Mask best = m & core_mask;
        unsigned syms = 1;
        for (unsigned sym = 1; sym < core_images.size(); ++sym) {
            Mask candidate = 0, rem = m;
            for (const auto& chunk : core_images[sym]) {
                candidate |= chunk[unsigned(rem) & 255];
                rem = rem >> 8;
            }
            if (before(candidate, best)) { best = candidate; syms = 0; }
            if (candidate == best) syms |= 1u << sym;
        }
        std::pair<Mask, Mask> ans;
        bool initial = true;
        for (; syms; syms &= syms - 1) {
            auto a = sorted_fibers(m, best, std::countr_zero(syms));
            if (initial || before(a.first, ans.first)) { ans = a; initial = false; }
        }
        return ans;
    }
    int strip(Mask& m, u64& stars) const {
        int moves = 0;
        for (Mask work = m; work;) {
            int i = first(work);
            Mask c = nb[i] & m;
            Mask other = c & ~bit[i];
#ifndef POLY_NO_STARS
            if (other && !(other & (other - 1))) {
                int j = first(other);
                Mask d = nb[j] & m;
                int leaves = count(d) - 1;
                if (leaves >= 2 && leaves <= 9) {
                    bool star = true;
                    for (Mask a = d & ~c; a; a &= a - 1) {
                        int z = first(a);
                        if ((nb[z] & m) != (other | bit[z])) { star = false; break; }
                    }
                    if (star) {
                        stars += star_bit(leaves);
                        work &= ~d; m &= ~d;
                        continue;
                    }
                }
            }
#endif
            bool clique = true;
            for (Mask a = other; a; a &= a - 1)
                if ((nb[first(a)] & m) != c) { clique = false; break; }
            if (clique) { work &= ~c; m &= ~c; ++moves; }
            else work &= work - 1;
        }
        return moves;
    }
    static u64 star_bit(int leaves) { return u64(1) << (8 * (leaves - 2)); }
    static int star_count(u64 stars, int leaves) { return (stars >> (8 * (leaves - 2))) & 255; }
    int pure_draft(Mask m, int pass, bool s, u64 stars) const {
        int base = pass, h = 0, spread[128];
        for (Mask r = m; r;) {
            int i = first(r);
            Mask nei = nb[i] & m & ~bit[i];
            if (!nei) throw std::logic_error("unstripped singleton");
            Mask c = (nb[first(nei)] | nb[i]) & m;
            int low = 256, high = 0;
            for (Mask undone = c; undone;) {
                int j = first(undone);
                Mask adj = nb[j] & m & ~bit[j];
                if (adj & ~c) return -1;
                Mask part = c & ~adj;
                if (part & ~undone) return -1;
                for (Mask a = part & ~bit[j]; a; a &= a - 1) {
                    int z = first(a);
                    if ((nb[z] & m & ~bit[z]) != adj) return -1;
                }
                int d = count(part);
                low = std::min(low, d); high = std::max(high, d);
                undone &= ~part;
            }
            base += low; spread[h++] = high - low;
            r &= ~c;
        }
        if (stars) for (int b = 2; b <= 9; ++b)
            for (int j = star_count(stars, b); j; --j) { ++base; spread[h++] = b - 1; }
        std::sort(spread, spread + h, std::greater<>());
        for (int j = s; j < h; j += 2) base += spread[j];
        return base;
    }
    bool at_least(Mask m, int pass, bool s, int k, u64 stars = 0, bool top = false) {
        ++nodes;
        pass += strip(m, stars);
        k -= pass & ~1;
        pass &= 1;
        if (!m) return pure_draft(m, pass, s, stars) >= k;
        int draft_stars = 0;
        bool turn = s;
        if (stars) for (int b = 9; b >= 2; --b) {
            int c = star_count(stars, b);
            draft_stars += c + (c + !turn) / 2 * (b - 1);
            turn ^= c & 1;
        }
        if (k <= pass + draft_stars + 1) return true;
        if (k > count(m) + pass + draft_stars) return false;
        auto [key, reps] = canonical(m);
        int flags = 1 + 2 * s + pass;
        auto& row = table[mix(hash_mask(key) + mix(stars) + flags) & (table.size() - 1)];
        auto matches = [&]() { return row.flags == flags && row.m == key && row.stars == stars; };
        int lb, ub;
        if (matches()) {
            ++hits[s];
            lb = row.lo; ub = row.hi;
        } else {
            int draft = pure_draft(key, pass, s, stars);
            if (draft >= 0) lb = ub = draft;
            else {
                Mask used = 0, left = key;
                int packing = 0, cover = 0;
                for (int i : order_pack) {
                    if (!(key & bit[i])) continue;
                    Mask c = nb[i] & key;
                    if (!(used & c)) { ++packing; used |= c; }
                    if (left & bit[i]) { ++cover; left &= ~chain[i]; }
                }
                if (k > pass + draft_stars + packing && k <= pass + draft_stars + cover) {
                    Mask tails = 0;
                    for (auto band : degree_masks) for (auto a = band & key; a; a &= a - 1) {
                        int i = first(a);
                        Mask predecessors = down[i] & tails;
                        if (predecessors) tails &= ~bit[first(predecessors)];
                        tails |= bit[i];
                    }
                    cover = std::min(cover, count(tails));
                }
                lb = pass + draft_stars + packing; ub = pass + draft_stars + cover;
            }
        }
        bool yes;
        if (k <= lb) { ++bounds[0]; yes = true; }
        else if (k > ub) { ++bounds[1]; yes = false; }
        else {
            yes = s;
            int t0 = stars ? 2 + (63 - std::countl_zero(stars)) / 8 : 0;
            if (t0) yes = at_least(key, pass + (s ? 0 : t0 - 1), !s, k - 1, stars - star_bit(t0));
            std::array<Mask, 64> false_twins;
            u64 seen = 0;
            if (yes == s) for (int i : (s ? order_s : order_p)) if (reps & bit[i]) {
                Mask open = key & nb[i] & ~bit[i];
                unsigned j = hash_mask(open) & 63;
                if ((seen >> j) & 1) {
                    if (false_twins[j] == open) continue;
                }
                false_twins[j] = open; seen |= u64(1) << j;
                if (top) std::cerr << "branch " << v[i].polynomial << std::flush;
                auto before = nodes;
                bool child = at_least(key & ~nb[i], pass, !s, k - 1, stars);
                if (top) std::cerr << " -> " << child << " (" << nodes - before << " nodes)\n";
                if (child != s) { yes = child; break; }
            }
            if (yes == s && stars) for (int b = t0; b >= 2; --b) if (star_count(stars, b)) {
                auto left = stars - star_bit(b);
                if (b != t0) yes = at_least(key, pass + (s ? 0 : b - 1), !s, k - 1, left);
                if (yes == s && !(b & 1)) yes = at_least(key, pass + (s ? b - 1 : 0), !s, k - 1, left);
                if (yes != s) break;
            }
            if (yes == s && pass) yes = at_least(key, 0, !s, k - 1, stars);
        }
        if (yes) lb = std::max(lb, k); else ub = std::min(ub, k - 1);
        if (matches()) { lb = std::max<int>(lb, row.lo); ub = std::min<int>(ub, row.hi); }
        if (lb > ub) throw std::logic_error("inconsistent minimax bounds");
        row = {key, stars, short(lb), short(ub), static_cast<unsigned char>(flags)};
        return yes;
    }
    int solve(Mask m, int pass, bool s, int lo, int hi, bool report) {
        while (lo < hi) {
            int k = (lo + hi + 1) / 2;
            auto start = std::chrono::steady_clock::now();
            auto prior = nodes;
            if (at_least(m, pass, s, k)) lo = k; else hi = k - 1;
            if (report) std::cerr << (s ? "S" : "P") << " threshold " << k << " => [" << lo << ',' << hi
                << "] nodes " << nodes - prior << " seconds "
                << std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count() << '\n';
        }
        return lo;
    }
    int run(int m, const std::string& mode, bool s, int p, int arg) {
        int passes = isolates.size();
        Mask board = all;
        int included = 0;
        if (p) {
            included = 1;
            auto it = std::find_if(v.begin(), v.end(), [p](auto a) { return int(a.polynomial) == p; });
            if (it != v.end()) board &= ~nb[it - v.begin()];
            else if (std::find(isolates.begin(), isolates.end(), p) != isolates.end()) --passes;
            else throw std::invalid_argument("opening outside board");
        }
        if (mode == "orbits") {
            std::vector<std::pair<unsigned, int>> openings;
            for (const auto& t : v) openings.emplace_back(t.polynomial, t.orbit);
            for (auto q : isolates) openings.emplace_back(q, -1);
            std::sort(openings.begin(), openings.end());
            for (auto [q, o] : openings) std::cout << q << ',' << o << '\n';
        } else if (mode == "positions") {
            for (std::string line; std::getline(std::cin, line);) {
                std::istringstream in(line);
                char side;
                int neutral;
                if (!(in >> side >> neutral) || (side != 'P' && side != 'S') || neutral < 0)
                    throw std::invalid_argument("expected SIDE NEUTRAL POLYNOMIAL...");
                board = 0;
                std::vector<unsigned> seen;
                for (unsigned q; in >> q;) {
                    if (std::find(seen.begin(), seen.end(), q) != seen.end())
                        throw std::invalid_argument("duplicate polynomial");
                    seen.push_back(q);
                    auto it = std::find_if(v.begin(), v.end(), [q](auto a) { return a.polynomial == q; });
                    if (it != v.end()) board |= bit[it - v.begin()];
                    else if (std::find(isolates.begin(), isolates.end(), q) != isolates.end()) ++neutral;
                    else throw std::invalid_argument("polynomial outside board");
                }
                if (!in.eof()) throw std::invalid_argument("invalid polynomial id");
                std::cout << solve(board, neutral, side == 'S', 0, count(board) + neutral, false) << '\n';
            }
        } else if (mode == "threshold") {
            bool yes = at_least(board, passes, s ^ included, arg - included, 0, true);
            std::cout << m << ',' << (s ? 'S' : 'P') << ',' << p << ',' << arg << ',' << yes << ',' << nodes << '\n';
        } else if (mode == "value") {
            int value = solve(board, passes, s ^ included, 0, count(board) + passes, true) + included;
            std::cout << m << ',' << (s ? 'S' : 'P') << ',' << p << ',' << value << ',' << nodes << '\n';
        } else if (mode == "openings") {
            std::vector<std::tuple<int, int, int>> openings;
            for (int i = 0; i < n; ++i)
                openings.emplace_back(v[i].polynomial, v[i].orbit, i);
            for (auto q : isolates) openings.emplace_back(q, -1, -1);
            std::sort(openings.begin(), openings.end());
            std::vector<std::pair<int, int>> values;
            for (auto [q, o, i] : openings) {
                auto it = std::find_if(values.begin(), values.end(), [=](auto a) { return a.first == o; });
                if (it != values.end() && arg) continue;
                auto b = i < 0 ? all : all & ~nb[i];
                int f = passes - (i < 0), value;
                if (it != values.end()) value = it->second;
                else {
                    std::cerr << "opening " << q << '\n';
                    value = 1 + solve(b, f, !s, 0, count(b) + f, true);
                    values.emplace_back(o, value);
                }
                std::cout << m << ',' << (s ? 'S' : 'P') << ',' << q << ',' << value << ',' << nodes << std::endl;
            }
        } else throw std::invalid_argument("unknown output mode");
        return 0;
    }
};

int main(int argc, char** argv) try {
    if (argc < 4 || argc > 7) throw std::invalid_argument(
        "solve DEGREE (value|threshold|openings|positions|orbits) (P|S) [OPENING=0] [THRESHOLD or ORBIT_ONLY=0] [TT_LOG2=20]");
    int m = std::stoi(argv[1]), p = argc > 4 ? std::stoi(argv[4]) : 0;
    int arg = argc > 5 ? std::stoi(argv[5]) : 0, lg = argc > 6 ? std::stoi(argv[6]) : 20;
    std::string side = argv[3];
    if (m < 1 || m > 7 || (side != "S" && side != "P") || lg < 0 || lg > 27)
        throw std::invalid_argument("degree, side, or table size outside supported range");
    if (m < 7) return Solver<u128>(m, lg).run(m, argv[2], side == "S", p, arg);
    return Solver<Wide>(m, lg).run(m, argv[2], side == "S", p, arg);
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 2;
}
