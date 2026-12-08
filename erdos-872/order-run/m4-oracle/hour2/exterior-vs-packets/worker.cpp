#include "integer_board.hpp"

#include <array>
#include <fstream>
#include <iostream>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>

using namespace std;

enum Role { PACKET, P_FALLBACK, ROOT, EXTERIOR_LOW, EXTERIOR_HIGH, SERVICE, S_FALLBACK, FORCED, ROLE_COUNT };
static constexpr array<const char*, ROLE_COUNT> names{
    "packet", "P_fallback", "root", "exterior_low", "exterior_high", "service", "S_fallback", "forced"
};

struct Event {
    int x, band, chain_dead, upper_dead, chain_left;
    Role role;
    bool exact = false;
};

struct SlotEvent {
    int ply, d, move, before, after;
    Role role;
    bool exact;
};

struct Counts {
    int moves = 0, chain_dead = 0, upper_dead = 0, exact = 0, chain_positive = 0, upper_positive = 0;
    void note(const Event& e) {
        ++moves;
        chain_dead += e.chain_dead;
        upper_dead += e.upper_dead;
        exact += e.exact;
        chain_positive += e.chain_dead > 0;
        upper_positive += e.upper_dead > 0;
    }
};

class Game {
    using Rank = pair<int64_t, int>;
    const IntegerBoard& b;
    const bool control;
    vector<uint8_t> live, target, discount, cone;
    vector<int> killer, normal, dead, removed;
    vector<int64_t> tag_weight, score;
    priority_queue<Rank> heap;
    array<Counts, ROLE_COUNT> totals{};
    vector<Event> history;
    unordered_map<int, vector<int>> chain_offers;
    vector<SlotEvent> slot_history;
    int phase = 0, left, high, low = 2, last_p = 0, normal_pos = 0;
    int switch_ply = 0, switch_x = 0, at_fallback = 0, living_targets = 0;
    int normal_entries = 0, premature_entries = 0;
    bool ban = false, band_loaded = false;

    bool disallowed(int d) const { return ban && d > b.sq && b.owner[d] == 0; }

    void dec_score(int d, int64_t delta) {
        if (!live[d]) return;
        score[d] += delta;
        if (score[d] < 0) throw logic_error("negative ticket mass");
        if (delta > 0 && band_loaded && b.phase[d] == phase && !disallowed(d))
            heap.emplace(score[d], -d);
    }

    void drop_tag(int x) {
        if (x <= b.half) return;
        int64_t& old = tag_weight[b.ix(x)];
        if (!old) return;
        for (int d : b.slots(x)) dec_score(d, -old);
        old = 0;
    }

    void release(int d) {
        if (!discount[d]) return;
        discount[d] = 0;
        b.each_upper_multiple(d, [&](int x) {
            int64_t& old = tag_weight[b.ix(x)];
            if (!live[x] || !old) return;
            auto slots = b.slots(x);
            if (find(slots.begin(), slots.end(), d) == slots.end()) return;
            int64_t now = b.weight(x, [&](int e) { return discount[e]; });
            for (int e : slots) dec_score(e, now - old);
            old = now;
        });
    }

    void load_band() {
        band_loaded = false;
        vector<Rank> items;
        for (int d : b.bands[phase]) if (!live[d] || disallowed(d)) release(d);
        for (int d : b.bands[phase]) if (live[d] && !disallowed(d))
            items.emplace_back(score[d], -d);
        heap = decltype(heap)(less<Rank>{}, std::move(items));
        band_loaded = true;
    }

    int top_worker() {
        while (phase < int(b.bands.size())) {
            if (!band_loaded) load_band();
            while (!heap.empty()) {
                auto [key, neg] = heap.top();
                int d = -neg;
                if (!live[d] || disallowed(d)) {
                    heap.pop();
                    continue;
                }
                if (key != score[d]) {
                    heap.pop();
                    heap.emplace(score[d], neg);
                    continue;
                }
                if (control && !ban && d > b.sq && !b.owner[d]) {
                    switch_ply = int(history.size()) + 1;
                    switch_x = d;
                    ban = true;
                    load_band();
                    continue;
                }
                return d;
            }
            ++phase;
            band_loaded = false;
        }
        return 0;
    }

    void note_p(int x) {
        last_p = 0;
        int r = b.owner[x];
        if (!r) return;
        if (!cone[r]) {
            if (b.phase[r] == phase && live[r]) {
                cone[r] = 1;
                normal.push_back(r);
                ++normal_entries;
            } else {
                cone[r] = 2;
                ++premature_entries;
            }
            b.each_upper_multiple(r, [&](int t) { drop_tag(t); });
        } else if (cone[r] == 1) {
            last_p = r;
        }
    }

    int local(int r) const {
        int best = 0, best_degree = -1;
        for (int x = r; x <= b.n; x += r) if (live[x]) {
            int k = 0;
            for (int d : b.ds(x)) k += live[d] && b.owner[d] == r;
            for (int y = 2 * x; y <= b.n; y += x) k += live[y];
            if (k > best_degree) {
                best = x;
                best_degree = k;
            }
        }
        return best;
    }

    pair<int, Role> choose_s() {
        if (last_p) if (int x = local(last_p)) return {x, SERVICE};
        int d = top_worker();
        if (d) return {d, b.owner[d] == d ? ROOT : d <= b.sq ? EXTERIOR_LOW : EXTERIOR_HIGH};
        while (normal_pos < int(normal.size())) {
            if (int x = local(normal[normal_pos])) return {x, SERVICE};
            ++normal_pos;
        }
        while (low <= b.n && (!live[low] || (low > b.sq && !b.owner[low]))) ++low;
        if (low <= b.n) return {low, S_FALLBACK};
        return {largest(), FORCED};
    }

    int largest() {
        while (!live[high]) --high;
        return high;
    }

    void unite(Event& e) {
        dead.clear();
        removed.clear();
        dead.push_back(e.x);
        for (int d : b.ds(e.x)) if (live[d]) dead.push_back(d);
        for (int y = 2 * e.x; y <= b.n; y += e.x) if (live[y]) dead.push_back(y);
        left -= int(dead.size());
        e.exact = target[e.x];
        for (int d : dead) {
            live[d] = 0;
            killer[d] = e.x;
            if (target[d]) {
                ++e.chain_dead;
                --living_targets;
                removed.push_back(d);
            }
            e.upper_dead += d > b.half;
        }
        for (int d : dead) drop_tag(d);
        for (int d : dead) if (b.phase[d] == phase) release(d);
        for (int d : dead) if (d > b.sq && !b.owner[d] && b.phase[d] >= 0) {
            auto it = chain_offers.find(d);
            if (it == chain_offers.end()) continue;
            int before = 0, after = 0;
            for (int t : it->second) {
                before += live[t] || killer[t] == e.x;
                after += live[t];
            }
            slot_history.push_back({int(history.size()) + 1, d, e.x, before, after, e.role, e.exact});
        }
    }

    void move(int x, Role role, bool report) {
        if (x < 2 || x > b.n || !live[x]) throw logic_error("illegal actual move");
        if (role <= P_FALLBACK) note_p(x);
        Event e{x, phase, 0, 0, living_targets, role};
        unite(e);
        if (e.role == EXTERIOR_HIGH && control)
            throw logic_error("control selected banned exterior slot");
        history.push_back(e);
        totals[role].note(e);
        if (report) {
            cout << "M " << x << ' ' << names[role] << ' ' << int(e.exact) << ' ' << e.band;
            for (int d : removed) cout << ' ' << d;
            cout << endl;
        }
    }

public:
    bool short_turn;
    Game(const IntegerBoard& b, bool control, bool short_turn, const vector<int>& targets)
        : b(b), control(control), live(b.n + 1, 1), target(b.n + 1), discount(b.n + 1),
          cone(b.n + 1), killer(b.n + 1), tag_weight(b.base_weight), score(b.base_score),
          left(b.n - 1), high(b.n), short_turn(short_turn) {
        live[0] = live[1] = 0;
        int low_cover = 0, high_cover = 0, high_assignment = 0, large_prime_root = 0;
        unordered_set<int> target_roots;
        for (int x : targets) {
            if (x <= b.half || x > b.n || target[x]) throw invalid_argument("bad target family");
            target[x] = 1;
            ++living_targets;
            bool lo = false, hi = false, hi_a = false;
            for (int d : b.ds(x)) if (b.phase[d] >= 0 && !b.owner[d]) {
                lo |= d <= b.sq;
                hi |= d > b.sq;
                if (d > b.sq) chain_offers[d].push_back(x);
            }
            for (int d : b.slots(x)) hi_a |= !b.owner[d] && d > b.sq;
            low_cover += lo;
            high_cover += hi;
            high_assignment += hi_a;
            large_prime_root += b.spf[b.owner[x]] == b.owner[x] && b.owner[x] > b.sq;
            target_roots.insert(b.owner[x]);
        }
        for (int x = 2; x <= b.n; ++x) discount[x] = b.phase[x] >= 0;
        cout << "I " << low_cover << ' ' << high_cover << ' ' << high_assignment << ' '
             << large_prime_root << ' ' << b.sq << ' ' << b.cutoff << ' '
             << chain_offers.size() << ' ' << target_roots.size() << endl;
    }

    void p(int x) {
        if (short_turn || x < 2 || x > b.n) throw invalid_argument("P protocol");
        if (!live[x]) {
            cout << "B " << killer[x] << endl;
            return;
        }
        move(x, PACKET, true);
        short_turn = true;
    }

    void s() {
        if (!short_turn) throw invalid_argument("S protocol");
        if (!left) {
            cout << "E" << endl;
            return;
        }
        auto [x, role] = choose_s();
        move(x, role, true);
        short_turn = false;
    }

    void finish(const string& path) {
        at_fallback = int(history.size());
        int remaining_before_fallback = living_targets;
        while (left) {
            if (short_turn) {
                auto [x, role] = choose_s();
                move(x, role, false);
            } else {
                move(largest(), P_FALLBACK, false);
            }
            short_turn = !short_turn;
        }
        if (living_targets) throw logic_error("unfinished targets");
        ofstream trace(path);
        if (!trace) throw logic_error("cannot write trace");
        for (const auto& e : history)
            trace << e.x << ',' << int(e.role) << ',' << e.band << ',' << e.chain_dead << ','
                  << e.exact << ',' << e.upper_dead << ',' << e.chain_left << '\n';
        if (!trace) throw logic_error("incomplete trace");
        ofstream slots(path + ".slots");
        if (!slots || slot_history.size() != chain_offers.size()) throw logic_error("incomplete offer trace");
        for (const auto& e : slot_history)
            slots << e.ply << ',' << e.d << ',' << e.move << ',' << names[e.role] << ','
                  << e.before << ',' << e.after << ',' << e.exact << '\n';
        if (!slots) throw logic_error("incomplete offer trace");
        cout << "F {\"plies\":" << history.size() << ",\"prefix_plies\":" << at_fallback
             << ",\"targets_at_fallback\":" << remaining_before_fallback
             << ",\"switch_ply\":" << switch_ply << ",\"switch_x\":" << switch_x
             << ",\"normal_entries\":" << normal_entries << ",\"premature_entries\":" << premature_entries;
        for (int i = 0; i < ROLE_COUNT; ++i) {
            const auto& e = totals[i];
            cout << ",\"" << names[i] << "\":[" << e.moves << ',' << e.chain_dead << ','
                 << e.upper_dead << ',' << e.exact << ',' << e.chain_positive << ',' << e.upper_positive << ']';
        }
        cout << '}' << endl;
    }
};

int main(int argc, char** argv) try {
    if (argc != 5) throw invalid_argument("worker N P|S full|control trace-path");
    int n = stoi(argv[1]);
    string starter = argv[2], variant = argv[3];
    if (n < 16 || n > 10'000'000 || (starter != "P" && starter != "S") ||
        (variant != "full" && variant != "control")) throw invalid_argument("invalid run arguments");
    int count;
    if (!(cin >> count) || count < 1 || count > n / 2) throw invalid_argument("missing targets");
    vector<int> targets(count);
    for (int& x : targets) if (!(cin >> x)) throw invalid_argument("incomplete targets");
    IntegerBoard b(n);
    Game g(b, variant == "control", starter == "S", targets);
    string op;
    while (cin >> op) {
        if (op == "p") {
            int x;
            if (!(cin >> x)) throw invalid_argument("missing P move");
            g.p(x);
        } else if (op == "s") {
            g.s();
        } else if (op == "f") {
            g.finish(argv[4]);
            return 0;
        } else {
            throw invalid_argument("unknown command");
        }
    }
    throw invalid_argument("incomplete match");
} catch (const exception& e) {
    cerr << e.what() << '\n';
    return 2;
}
