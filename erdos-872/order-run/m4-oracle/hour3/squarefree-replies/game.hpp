#pragma once

#include "kernel.hpp"

#include <map>
#include <queue>
#include <string>
#include <tuple>
#include <utility>

using namespace std;
using Key = tuple<int64_t, int64_t, int>;
using Keys = priority_queue<Key>;

struct Move {
    int x, removed, live, bank;
    int64_t edges;
    bool shortener;
};

struct Game {
    const Kernel& b;
    const bool cash, reverse;
    vector<uint8_t> live;
    vector<uint16_t> down;
    vector<int> up, dead;
    vector<int64_t> mass, repriced;
    Keys pp, ss;
    int64_t edges = 0;
    int left, bank = 0, ply = 0, s_ply = 0;
    bool shortener;
    uint64_t history = 14695981039346656037ULL;
    uint64_t state = 0;
    char srule = 'c';

    Game(const Kernel& b, bool starter, bool cash, bool reverse)
        : b(b), cash(cash), reverse(reverse), live(b.label.size(), 1), down(b.label.size()),
          up(b.initial_up), mass(b.ticket_mass), left(int(b.label.size()) - 1), shortener(starter) {
        live[0] = 0;
        vector<Key> p, s;
        for (int x = 1; x < int(b.label.size()); ++x) {
            down[x] = uint16_t(b.divisors(x).size());
            edges += up[x];
            if (!up[x] && down[x]) p.push_back(pkey(x));
            if (!down[x] && up[x]) s.push_back(skey(x));
        }
        pp = Keys(less<Key>{}, std::move(p));
        ss = Keys(less<Key>{}, std::move(s));
    }

    int64_t shield(int x) const {
        int64_t sum = 0;
        for (int d : b.divisors(x)) if (live[d]) sum += int64_t(up[d]) * up[d];
        return sum;
    }

    int prank(int x) const { return reverse ? -x : x; }
    int srank(int x) const { return -prank(x); }

    Key pkey(int x) const {
        auto threat = shield(x);
        return cash ? Key(down[x], threat, prank(x)) : Key(threat, down[x], prank(x));
    }
    Key skey(int x) const {
        return {srule == 'c' ? mass[x] : 0, srule == 'l' ? 0 : up[x], srank(x)};
    }
    void change_s_rule(char rule) {
        srule = rule;
        vector<Key> s;
        for (int x = 1; x < int(live.size()); ++x) if (slegal(x)) s.push_back(skey(x));
        ss = Keys(less<Key>{}, std::move(s));
    }
    pair<int, int> refresh_coupons(char mechanism = 'b') {
        vector<int64_t> tickets(live.size());
        fill(mass.begin(), mass.end(), 0);
        array<int, 128> one{};
        int faces = 0, previously_unticketed = 0;
        for (int x = 1; x < int(live.size()); ++x) if (plegal(x)) {
            int64_t old = repriced.empty() ? b.coupons[x] : repriced[x];
            if (!old && mechanism == 'p') continue;
            ++faces;
            previously_unticketed += !old;
            tickets[x] = old;
            if (!old || mechanism != 's') {
                for (int d : b.divisors(x)) if (live[d]) {
                    int& slot = one[b.band[d]];
                    slot = slot ? -1 : d;
                }
                double w = Kernel::unit;
                for (int d : b.divisors(x)) if (live[d]) {
                    int& slot = one[b.band[d]];
                    if (slot > 0) w *= b.price[slot];
                    slot = 0;
                }
                tickets[x] = llround(w);
            }
            for (int d : b.divisors(x)) if (live[d]) mass[d] += tickets[x];
        }
        repriced = std::move(tickets);
        change_s_rule('c');
        return {faces, previously_unticketed};
    }
    bool plegal(int x) const { return live[x] && !up[x] && down[x]; }
    bool slegal(int x) const { return live[x] && !down[x] && up[x]; }

    int ptop(Keys& heap, bool take) const {
        while (!heap.empty()) {
            auto old = heap.top();
            int x = abs(get<2>(old));
            if (!plegal(x)) {
                heap.pop();
                continue;
            }
            auto now = pkey(x);
            if (now == old) {
                if (take) heap.pop();
                return x;
            }
            heap.pop();
            heap.push(now);
        }
        return 0;
    }

    int stop() {
        while (!ss.empty()) {
            auto old = ss.top();
            int x = abs(get<2>(old));
            if (!slegal(x)) {
                ss.pop();
                continue;
            }
            auto now = skey(x);
            if (now == old) return x;
            ss.pop();
            ss.push(now);
        }
        return 0;
    }

    int isolated_min() const {
        for (int x = 1; x < int(live.size()); ++x) if (live[x] && !up[x] && !down[x]) return x;
        return 0;
    }

    Move play(int x, bool intervention = false) {
        bool isolated_s = intervention && shortener && x > 0 && live[x] && !up[x] && !down[x];
        if (x <= 0 || (!isolated_s && (shortener ? !slegal(x) : !plegal(x))))
            throw logic_error("illegal endpoint");
        dead.clear();
        dead.push_back(x);
        if (shortener) {
            b.multiples(x, [&](int y) { if (live[y]) dead.push_back(y); });
        } else {
            for (int d : b.divisors(x)) if (live[d]) dead.push_back(d);
        }
        int size = int(dead.size());
        if (size != 1 + (shortener ? up[x] : down[x])) throw logic_error("live closure count");
        left -= size;
        if (shortener) ++s_ply;
        else bank += size;
        ++ply;
        history = (history ^ (uint64_t(b.label[x]) * 2 + shortener)) * 1099511628211ULL;
        for (int v : dead) {
            live[v] = 0;
            edges -= up[v];
            uint64_t z = uint64_t(v) + 0x9e3779b97f4a7c15ULL;
            z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
            z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
            state ^= z ^ (z >> 31);
        }
        if (shortener) {
            for (int v : dead) for (int d : b.divisors(v)) if (live[d]) {
                --edges;
                mass[d] -= repriced.empty() ? b.coupons[v] : repriced[v];
                if (!--up[d] && down[d]) pp.push(pkey(d));
            }
        } else {
            for (int v : dead) if (up[v]) b.multiples(v, [&](int y) {
                if (live[y] && !--down[y] && up[y]) ss.push(skey(y));
            });
        }
        if (edges < 0) throw logic_error("negative edge count");
        Move out{b.label[x], size, left, bank, edges, shortener};
        shortener = !shortener;
        return out;
    }

    Move policy_move() { return play(shortener ? stop() : ptop(pp, false)); }

    int score() const {
        if (edges) throw logic_error("cannot compress interacting tail");
        return bank + (left + !shortener) / 2;
    }

    int64_t phase_score() const {
        return edges ? int64_t(2) * bank + left : int64_t(2) * score();
    }
};

struct Line {
    int final = 0, p_reply = 0, p_bank = 0, s_kill = 0, stop_ply = 0, stop_bank = 0, stop_live = 0;
    int64_t phi2 = 0, phi8 = 0, phi32 = 0;
    bool stop_s = false;
    vector<Move> moves;
};

inline Line finish(Game& g, int first, bool trace) {
    Line out;
    auto record = [&](const Move& m, int i) {
        if (trace) out.moves.push_back(m);
        if (first && i == 1) out.s_kill = m.removed;
        if (first && i == 2) {
            out.p_reply = m.x;
            out.p_bank = m.removed;
        }
        if (i == 2) out.phi2 = g.phase_score();
        if (i == 8) out.phi8 = g.phase_score();
        if (i == 32) out.phi32 = g.phase_score();
    };
    int i = 0;
    if (first) record(g.play(first, true), ++i);
    while (g.edges) record(g.policy_move(), ++i);
    if (i < 2) out.phi2 = g.phase_score();
    if (i < 8) out.phi8 = g.phase_score();
    if (i < 32) out.phi32 = g.phase_score();
    out.final = g.score();
    out.stop_ply = g.ply;
    out.stop_bank = g.bank;
    out.stop_live = g.left;
    out.stop_s = g.shortener;
    return out;
}

struct Option {
    string tags;
    int64_t coface = 0;
    int hot = 0, max_kill = 0;
};

inline map<int, Option> candidates(Game& g, bool short_menu) {
    map<int, Option> out;
    auto add = [&](int x, const string& tag) {
        if (!x) return;
        auto& t = out[x].tags;
        if (!t.empty()) t += '+';
        t += tag;
    };
    int initial = g.stop();
    add(initial, "coupon");
    int cheap1 = 0, cheap2 = 0, up1 = 0, up2 = 0, next_coupon = 0;
    const auto& b = g.b;
    for (int x = 1; x < int(b.label.size()); ++x) if (g.slegal(x)) {
        if (!cheap1) cheap1 = x;
        else if (!cheap2) cheap2 = x;
        auto vk = [&](int i) { return pair(g.up[i], -i); };
        if (vk(x) > vk(up1)) { up2 = up1; up1 = x; }
        else if (vk(x) > vk(up2)) up2 = x;
        if (x != initial && g.skey(x) > g.skey(next_coupon)) next_coupon = x;
    }
    add(cheap1, "least");
    if (!short_menu) add(cheap2, "least2");
    add(up1, "up");
    if (!short_menu) add(up2, "up2");
    add(next_coupon, "coupon2");
    Keys hot = g.pp;
    map<int, pair<int64_t, int>> coface;
    int best_low = 0;
    for (int i = 0; i < 64; ++i) {
        int y = g.ptop(hot, true);
        if (!y) break;
        vector<int> mins;
        for (int d : b.divisors(y)) if (g.slegal(d)) mins.push_back(d);
        if (mins.empty()) throw logic_error("nonisolated maximum without minimum");
        if (!i) {
            best_low = *min_element(mins.begin(), mins.end(), [&](int a, int b) {
                return pair(g.up[a], a) < pair(g.up[b], b);
            });
        }
        int64_t level = (1'000'000LL * (g.down[y] + 1) / int(mins.size())) / (i + 1);
        for (int d : mins) {
            coface[d].first += level;
            ++coface[d].second;
        }
    }
    add(best_low, "punish");
    vector<Key> top, lean;
    for (auto [x, v] : coface) {
        top.emplace_back(v.first, v.second, -x);
        lean.emplace_back(int64_t(v.first / sqrt(g.up[x] + 1.)), v.second, -x);
    }
    sort(top.rbegin(), top.rend());
    sort(lean.rbegin(), lean.rend());
    for (int i = 0; i < min(short_menu ? 1 : 3, int(top.size())); ++i)
        add(-get<2>(top[i]), "coface" + to_string(i + 1));
    if (!lean.empty()) add(-get<2>(lean[0]), "cheapcoface");
    for (auto& [x, o] : out) {
        o.coface = coface[x].first;
        o.hot = coface[x].second;
        b.multiples(x, [&](int y) { o.max_kill += g.live[y] && !g.up[y]; });
    }
    return out;
}
