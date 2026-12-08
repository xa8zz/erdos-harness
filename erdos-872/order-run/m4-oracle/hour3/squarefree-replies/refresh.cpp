#include "game.hpp"

#include <iostream>
#include <set>

static void drop_three(int n, bool cash = false, bool reverse = false) {
    Kernel b(n, 2);
    Game first(b, true, cash, reverse);
    int p = first.stop();
    if (b.label[p] != 3) throw logic_error("coupon did not open with 3");
    first.play(p);
    Game stale = first;
    auto [faces, added] = first.refresh_coupons();
    int live = first.left;
    int64_t edges = first.edges;
    Kernel pruned(n, 3);
    Game b3(pruned, false, cash, reverse);
    if (b3.edges != edges || b3.left != live) throw logic_error("pruning 3 did not produce B=3");
    for (int y = 1; y < int(pruned.label.size()); ++y) {
        int x = b.index[pruned.label[y]];
        if (!stale.live[x] || (b.coupons[x] && b.coupons[x] != pruned.coupons[y]) ||
            first.repriced[x] != pruned.coupons[y] || first.mass[x] != b3.mass[y] ||
            (pruned.coupons[y] && !b.coupons[x]) != bool(pruned.coupons[y] && pruned.label[y] <= n / 3))
            throw logic_error("fresh board labels or ticket weights differ");
    }
    auto refresh = finish(first, 0, false), old = finish(stale, 0, false);
    auto equivalent = finish(b3, 0, false);
    if (equivalent.final != refresh.final) throw logic_error("fresh ticket continuation is not equivalent");
    if (cash || reverse) cout << "cutoff-control," << n << ',' << (cash ? "cash" : "shield")
                             << ',' << (reverse ? "reverse" : "label") << ',';
    else cout << "cutoff," << n << ',';
    cout << live << ',' << edges << ',' << faces << ',' << added << ','
         << old.final << ',' << refresh.final << ',' << equivalent.final << ',' << old.final - refresh.final << endl;
}

static void matched(const Kernel& b, bool shortener) {
    Game g(b, shortener, false, false), ordinary = g;
    auto base = finish(ordinary, 0, false);
    bool starter = shortener;
    set<int> stops{0, 1, 4, 16, ordinary.s_ply / 16, ordinary.s_ply / 4, ordinary.s_ply / 2};
    int64_t init = g.edges;
    int64_t next = init / 2;
    while (g.edges) {
        if (g.shortener && (stops.contains(g.s_ply) || (next && g.edges <= next))) {
            while (next && g.edges <= next) next /= 2;
            Game f = g;
            auto [faces, added] = f.refresh_coupons();
            int d = f.stop();
            auto line = finish(f, d, false);
            cout << "refresh," << b.n << ',' << b.B << ',' << (starter ? 'S' : 'P') << ','
                 << g.s_ply << ',' << g.ply << ',' << g.history << ',' << g.bank << ',' << g.left << ','
                 << g.edges << ',' << init << ',' << faces << ',' << added << ',' << b.label[g.stop()] << ','
                 << b.label[d] << ',' << base.final << ',' << line.final << ',' << base.final - line.final << '\n';
        }
        g.policy_move();
    }
}

static void split(const Kernel& b, bool shortener) {
    Game g(b, shortener, false, false), ordinary = g;
    auto base = finish(ordinary, 0, false);
    const set<int> stops{1, 10, 11, 16, 20, 49};
    while (g.edges && g.s_ply <= *stops.rbegin()) {
        if (g.shortener && stops.contains(g.s_ply)) {
            for (auto [name, change] : {pair{"support", 's'}, pair{"price", 'p'}, pair{"both", 'b'}}) {
                Game fresh = g;
                auto [faces, added] = fresh.refresh_coupons(change);
                int x = fresh.stop();
                auto branch = finish(fresh, x, false);
                cout << "refresh-split," << b.n << ',' << b.B << ',' << (shortener ? 'S' : 'P') << ',' << name
                     << ',' << g.s_ply << ',' << g.ply << ',' << g.history << ',' << g.edges << ',' << faces
                     << ',' << added << ',' << b.label[g.stop()] << ',' << b.label[x] << ',' << base.final << ','
                     << branch.final << ',' << base.final - branch.final << '\n';
            }
        }
        g.policy_move();
    }
}

static int one_renewal_score(const Game& g, char mechanism) {
    Game renewal = g;
    renewal.refresh_coupons(mechanism);
    return finish(renewal, 0, false).final;
}

static void periodic(const Kernel& b, bool shortener, char mode, bool split_first = false) {
    Game g(b, shortener, false, false), ordinary = g;
    auto base = finish(ordinary, 0, false);
    const char starter = shortener ? 'S' : 'P';
    int64_t next = g.edges / 2;
    int cuts = 0, forecast = base.final, tested = 0;
    int64_t added = 0;
    while (g.edges) {
        if (g.shortener && next && g.edges <= next) {
            while (next && g.edges <= next) next /= 2;
            if (mode == 'p') {
                auto counts = g.refresh_coupons();
                ++cuts;
                added += counts.second;
            } else {
                Game fresh = g;
                auto [faces, new_faces] = fresh.refresh_coupons();
                int old_pick = g.stop(), new_pick = fresh.stop();
                Game forecast_game = fresh;
                int estimate = finish(forecast_game, 0, false).final;
                bool apply = mode == 'a' || estimate < forecast;
                if (split_first && tested < 4) {
                    int support_score = one_renewal_score(g, 's');
                    int price_score = one_renewal_score(g, 'p');
                    cout << "refresh-audit-split," << b.n << ',' << b.B << ',' << starter << ',' << g.s_ply << ','
                         << g.ply << ',' << g.history << ',' << new_faces << ',' << forecast << ','
                         << support_score << ',' << price_score << ',' << estimate << '\n';
                }
                ++tested;
                cout << "refresh-cut," << b.n << ',' << b.B << ',' << starter << ','
                     << (mode == 'a' ? "always" : "select") << ',' << g.s_ply << ',' << g.ply
                     << ',' << g.history << ',' << g.edges << ',' << g.left << ',' << faces << ',' << new_faces
                     << ',' << b.label[old_pick] << ',' << b.label[new_pick] << ',' << forecast << ','
                     << estimate << ',' << int(apply) << '\n';
                if (apply) {
                    g.mass.swap(fresh.mass);
                    g.repriced.swap(fresh.repriced);
                    g.ss.swap(fresh.ss);
                    forecast = estimate;
                    added += new_faces;
                    ++cuts;
                }
            }
        }
        g.policy_move();
    }
    if (mode == 'p') {
        cout << "periodic," << b.n << ',' << b.B << ',' << starter << ','
             << cuts << ',' << added << ',' << base.final << ',' << g.score() << ',' << base.final - g.score()
             << ',' << g.ply << ',' << g.bank << ',' << g.left << endl;
    } else {
        if (forecast != g.score()) throw logic_error("refresh forecast does not telescope");
        cout << "refresh-path," << b.n << ',' << b.B << ',' << starter << ','
             << (mode == 'a' ? "always" : "select") << ',' << tested << ',' << cuts << ','
             << added << ',' << base.final << ',' << g.score() << ',' << base.final - g.score() << endl;
    }
}

int main(int argc, char** argv) try {
    if (argc != 3)
        throw invalid_argument("refresh N cutoff|cutoff-cash|cutoff-reverse|2|3|periodic[2|3]|audit[2|3]|audit-split[2|3]|select[2|3]|split[2|3]");
    int n = stoi(argv[1]);
    string mode = argv[2];
    if (n < 1000 || n > 10'000'000 ||
        (mode != "cutoff" && mode != "cutoff-cash" && mode != "cutoff-reverse" &&
         mode != "2" && mode != "3" && mode != "periodic2" && mode != "periodic3" &&
         mode != "audit2" && mode != "audit3" && mode != "audit-split2" && mode != "audit-split3" &&
         mode != "select2" && mode != "select3" &&
         mode != "split2" && mode != "split3"))
        throw invalid_argument("invalid refresh arguments");
    if (mode.starts_with("cutoff")) drop_three(n, mode == "cutoff-cash", mode == "cutoff-reverse");
    else {
        Kernel b(n, stoi(mode.substr(mode.size() - 1)));
        if (mode.starts_with("split")) {
            split(b, false);
            split(b, true);
        } else if (mode.size() > 1) {
            periodic(b, false, mode[0], mode.starts_with("audit-split"));
            periodic(b, true, mode[0], mode.starts_with("audit-split"));
        } else {
            matched(b, false);
            matched(b, true);
        }
    }
} catch (const exception& e) {
    cerr << e.what() << '\n';
    return 2;
}
