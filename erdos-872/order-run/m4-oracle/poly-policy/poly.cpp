#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <queue>
#include <span>
#include <stdexcept>
#include <string>
#include <string_view>
#include <utility>
#include <vector>
#ifdef __PCLMUL__
#include <immintrin.h>
#endif

using namespace std;

static int poly_mul(uint32_t a, uint32_t b) {
#ifdef __PCLMUL__
    auto z = _mm_clmulepi64_si128(_mm_cvtsi32_si128(a), _mm_cvtsi32_si128(b), 0);
    return _mm_cvtsi128_si32(z);
#else
    uint32_t z = 0;
    while (b) {
        z ^= a << countr_zero(b);
        b &= b - 1;
    }
    return z;
#endif
}

struct Board {
    int M, top, end;
    vector<int> offset, divs;
    int top_irreducibles = 0;

    explicit Board(int m) : M(m), top(1 << M), end(2 * top), offset(end + 1) {
        for (int d = 2; d < top; ++d)
            each_multiple(d, [&](int x) { ++offset[x + 1]; });
        for (int x = 0; x < end; ++x) offset[x + 1] += offset[x];
        divs.resize(offset.back());
        auto cursor = offset;
        for (int d = 2; d < top; ++d)
            each_multiple(d, [&](int x) { divs[cursor[x]++] = d; });
        for (int x = top; x < end; ++x) top_irreducibles += irreducible(x);
    }

    int quotient_end(int x) const { return 1 << (M + 2 - bit_width(unsigned(x))); }
    template<class F> void each_multiple(int x, F f) const {
        int bound = quotient_end(x);
        for (int q = 2; q < bound; ++q) f(poly_mul(x, q));
    }
    span<const int> divisors(int x) const {
        return span(divs).subspan(offset[x], offset[x + 1] - offset[x]);
    }
    bool irreducible(int x) const { return offset[x] == offset[x + 1]; }
};

struct Buckets {
    vector<int> head, prev, next;
    int hi = 0, lo;

    Buckets(int labels, int max_key)
        : head(max_key + 1), prev(labels), next(labels), lo(max_key + 1) {}

    void insert(int x, int k) {
        prev[x] = 0;
        next[x] = head[k];
        if (head[k]) prev[head[k]] = x;
        head[k] = x;
        hi = max(hi, k);
        if (k) lo = min(lo, k);
    }
    void erase(int x, int k) {
        if (prev[x]) next[prev[x]] = next[x];
        else head[k] = next[x];
        if (next[x]) prev[next[x]] = prev[x];
    }
    void dec(int x, int k) {
        erase(x, k);
        insert(x, k - 1);
    }
    int maximum() {
        while (hi && !head[hi]) --hi;
        return head[hi];
    }
    int min_positive() {
        while (lo <= hi && !head[lo]) ++lo;
        return lo <= hi ? head[lo] : 0;
    }
};

using Item = pair<int64_t, int>;
using Heap = priority_queue<Item>;

struct PolicyP {
    string scope;
    int comp;
    bool maximal() const { return scope.starts_with("max"); }
    bool real_fallback() const { return scope.ends_with("-real"); }
};

struct Match {
    const Board& b;
    const PolicyP p;
    const string s;
    const bool rev, trace, topkill, divkill, anti;
    vector<uint8_t> live, dirty_target, dirty_kill;
    vector<int> up, down, dead, targets, changed, weight;
    vector<int64_t> kills, cap;
    Buckets degree, multiple_degree;
    Heap pp, ss;
    int left, high, low = 2, prime = 2;
    int plies = 0, first_p = 0, first_s = 0, p_lower = 0, p_positive = 0;
    int64_t p_block_irr = 0, p_block_comp = 0, isolated = 0;

    Match(const Board& board, PolicyP policy_p, string policy_s, bool reverse, bool tracing)
        : b(board), p(std::move(policy_p)), s(std::move(policy_s)), rev(reverse), trace(tracing),
          topkill(s == "topkill"), divkill(s == "divkill"), anti(s == "anti"),
          live(b.end, 1), dirty_target(anti ? b.end : 0), dirty_kill(anti ? b.end : 0),
          up(b.end), down(b.end), weight(anti ? b.end : 0),
          kills((topkill || anti) ? b.end : 0), cap(anti ? b.end : 0),
          degree(b.end, 2 * b.top), multiple_degree(divkill ? b.end : 0, divkill ? b.top : 0),
          left(b.end - 2), high(b.end - 1) {
        live[0] = live[1] = 0;
        for (int k = 2; k < b.end; ++k) {
            int x = label(k);
            up[x] = b.quotient_end(x) - 2;
            down[x] = int(b.divisors(x).size());
            degree.insert(x, up[x] + down[x]);
            if (divkill) multiple_degree.insert(x, up[x]);
        }
        vector<Item> pi, si;
        for (int x = b.top; x < b.end; ++x) {
            auto v = pscore(x);
            if (v) pi.emplace_back(v, label(x));
            if (topkill) for (int d : b.divisors(x)) ++kills[d];
            if (anti) {
                weight[x] = target_weight(x);
                for (int d : b.divisors(x)) kills[d] += weight[x];
            }
        }
        if (topkill || anti) for (int x = 2; x < b.top; ++x) {
            if (anti) cap[x] = kills[x];
            if (kills[x]) si.emplace_back(kills[x], -label(x));
        }
        pp = Heap(less<Item>{}, std::move(pi));
        ss = Heap(less<Item>{}, std::move(si));
    }

    int label(int x) const {
        if (!rev) return x;
        unsigned h = bit_floor(unsigned(x));
        return x ^ (h - 1);
    }

    int64_t pscore(int x) const {
        int64_t sum = 0;
        for (int d : b.divisors(x)) if (live[d]) {
            int64_t k = up[d];
            sum += k * k * (b.irreducible(d) ? 100 : p.comp);
        }
        return sum;
    }

    int highest() {
        while (!live[label(high)]) --high;
        return label(high);
    }

    Item choose_p() {
        while (!pp.empty()) {
            auto [bound, rank] = pp.top();
            int x = label(rank);
            if (!live[x]) {
                pp.pop();
                continue;
            }
            auto v = pscore(x);
            if (v == bound) return {v, x};
            pp.pop();
            if (v) pp.emplace(v, rank);
        }
        if (!p.real_fallback() && (p.maximal() || high >= b.top)) {
            int x = highest();
            if (p.maximal() || x >= b.top) return {0, x};
        }
        int x = degree.min_positive();
        return {0, x ? x : highest()};
    }

    Item choose_s() {
        if (s == "prime") {
            while (prime < b.end && !(live[label(prime)] && b.irreducible(label(prime)))) ++prime;
            if (prime < b.end) return {0, label(prime)};
            while (!live[label(low)]) ++low;
            return {0, label(low)};
        }
        if (divkill) {
            int x = multiple_degree.maximum();
            if (up[x]) return {up[x], x};
        }
        while (!ss.empty()) {
            auto [bound, neg_rank] = ss.top();
            int x = label(-neg_rank);
            if (!live[x] || (anti && cap[x] != bound)) {
                ss.pop();
                continue;
            }
            auto v = kills[x];
            if (v == bound) return {v, x};
            ss.pop();
            if (anti) cap[x] = v;
            if (v) ss.emplace(v, neg_rank);
        }
        return {0, degree.maximum()};
    }

    int target_weight(int x) const {
        if (!live[x] || up[x]) return 0;
        int den = 1 + down[x];
        return (65536 + den / 2) / den;
    }

    void touch_target(int x) {
        if (dirty_target[x]) return;
        dirty_target[x] = 1;
        targets.push_back(x);
    }

    void refresh_counter() {
        for (int t : targets) {
            dirty_target[t] = 0;
            int w = target_weight(t), diff = w - weight[t];
            if (!diff) continue;
            weight[t] = w;
            for (int d : b.divisors(t)) if (live[d]) {
                kills[d] += diff;
                if (!dirty_kill[d]) {
                    dirty_kill[d] = 1;
                    changed.push_back(d);
                }
            }
        }
        for (int d : changed) {
            dirty_kill[d] = 0;
            if (kills[d] > cap[d]) {
                cap[d] = kills[d];
                ss.emplace(cap[d], -label(d));
            }
        }
        targets.clear();
        changed.clear();
    }

    void erase_closed(int x) {
        dead.clear();
        dead.push_back(x);
        for (int d : b.divisors(x)) if (live[d]) dead.push_back(d);
        b.each_multiple(x, [&](int t) { if (live[t]) dead.push_back(t); });
        left -= int(dead.size());
        for (int v : dead) {
            live[v] = 0;
            degree.erase(v, up[v] + down[v]);
            if (divkill) multiple_degree.erase(v, up[v]);
            if (anti && weight[v]) touch_target(v);
        }
        for (int v : dead) {
            for (int d : b.divisors(v)) if (live[d]) {
                degree.dec(d, up[d] + down[d]);
                if (divkill) multiple_degree.dec(d, up[d]);
                if (topkill && v >= b.top) --kills[d];
                if (--up[d] == 0) {
                    if (p.maximal()) {
                        auto score = pscore(d);
                        if (score) pp.emplace(score, label(d));
                    }
                    if (anti) touch_target(d);
                }
            }
            b.each_multiple(v, [&](int t) {
                if (!live[t]) return;
                degree.dec(t, up[t] + down[t]);
                --down[t];
                if (anti && !up[t]) touch_target(t);
            });
        }
        if (anti) refresh_counter();
    }

    void simulate(bool short_turn) {
        while (left) {
            auto [score, x] = short_turn ? choose_s() : choose_p();
            if (x < 2 || x >= b.end || !live[x]) throw logic_error("illegal move");
            if (short_turn) {
                if (!first_s) first_s = x;
            } else {
                if (!first_p) first_p = x;
                p_lower += x < b.top;
                p_positive += score > 0;
                for (int d : b.divisors(x)) if (live[d]) {
                    if (b.irreducible(d)) ++p_block_irr;
                    else ++p_block_comp;
                }
            }
            isolated += !up[x] && !down[x];
            if (trace) cerr << (short_turn ? "S" : "P") << ',' << x << ',' << left
                            << ',' << up[x] << ',' << down[x] << ',' << score << '\n';
            if (!up[x] && !down[x]) {
                live[x] = 0;
                --left;
                degree.erase(x, 0);
                if (divkill) multiple_degree.erase(x, 0);
            } else {
                erase_closed(x);
            }
            ++plies;
            short_turn = !short_turn;
        }
    }
};

static vector<string> split(string_view input) {
    vector<string> out;
    while (true) {
        auto pos = input.find(',');
        out.emplace_back(input.substr(0, pos));
        if (pos == string_view::npos) return out;
        input.remove_prefix(pos + 1);
    }
}

static vector<int> weights(string_view input) {
    vector<int> out;
    for (const string& part : split(input)) {
        if (part == "1") out.push_back(100);
        else if (part == ".25") out.push_back(25);
        else if (part == ".1") out.push_back(10);
        else if (part == ".03") out.push_back(3);
        else if (part == "0") out.push_back(0);
        else throw invalid_argument("unknown composite weight " + part);
    }
    return out;
}

int main(int argc, char** argv) try {
    if (argc < 7 || argc > 8)
        throw invalid_argument("poly M top|max|top-real|max-real[,..] 1,.25,.1,.03,0 "
                               "topkill|divkill|prime|anti[,..] P|S|both label|reverse|both [trace]");
    int m = stoi(argv[1]);
    if (m < 1 || m > 22) throw invalid_argument("require 1 <= M <= 22");
    auto scopes = split(argv[2]), ss = split(argv[4]);
    auto ws = weights(argv[3]);
    string starter = argv[5], tie = argv[6];
    if (starter != "P" && starter != "S" && starter != "both")
        throw invalid_argument("unknown starter " + starter);
    if (tie != "label" && tie != "reverse" && tie != "both")
        throw invalid_argument("unknown tie rule " + tie);
    for (auto& scope : scopes) {
        if (scope != "top" && scope != "max" && scope != "top-real" && scope != "max-real")
            throw invalid_argument("unknown P scope " + scope);
    }
    for (auto& s : ss) {
        if (s != "topkill" && s != "divkill" && s != "prime" && s != "anti")
            throw invalid_argument("unknown S policy " + s);
    }
    bool trace = argc == 8 && string_view(argv[7]) == "trace";
    if (argc == 8 && !trace) throw invalid_argument("unknown final argument");
    Board b(m);
    cout << "M,N,P_scope,composite_pct,S,starter,tie,plies,first_P,first_S,P_lower,"
            "P_positive,P_live_irr_blocked,P_live_comp_blocked,isolated_plays,top_irr\n";
    for (auto& scope : scopes) for (int w : ws) for (auto& s : ss)
        for (bool starts_s : {false, true}) for (bool rev : {false, true}) {
            string a = starts_s ? "S" : "P", t = rev ? "reverse" : "label";
            if ((starter != "both" && starter != a) || (tie != "both" && tie != t)) continue;
            if (trace) cerr << "match," << m << ',' << scope << ',' << w << ',' << s
                            << ',' << a << ',' << t << '\n';
            Match g(b, {scope, w}, s, rev, trace);
            g.simulate(starts_s);
            cout << m << ',' << b.end - 2 << ',' << scope << ',' << w << ',' << s
                 << ',' << a << ',' << t << ',' << g.plies << ',' << g.first_p << ','
                 << g.first_s << ',' << g.p_lower << ',' << g.p_positive << ','
                 << g.p_block_irr << ',' << g.p_block_comp << ',' << g.isolated << ','
                 << b.top_irreducibles << endl;
        }
} catch (const exception& e) {
    cerr << e.what() << '\n';
    return 2;
}
