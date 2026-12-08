#include "game.hpp"

#include <fstream>
#include <iostream>
#include <set>

static void write_trace(const string& path, const vector<Move>& prefix, const Line& line) {
    if (path.empty()) return;
    ofstream file(path);
    if (!file) throw logic_error("could not write witness");
    auto row = [&](const Move& m) {
        file << (m.shortener ? 'S' : 'P') << ',' << m.x << ',' << m.removed << ',' << m.live << ','
             << m.bank << ',' << m.edges << '\n';
    };
    for (const auto& m : prefix) row(m);
    for (const auto& m : line.moves) row(m);
    file << "tail," << (line.stop_s ? 'S' : 'P') << ',' << line.stop_live << ',' << line.stop_bank << ','
         << line.final << '\n';
    if (!file) throw logic_error("incomplete witness");
}

static void run(const Kernel& b, bool is_s, bool cash, bool reverse, const string& mode, const string& trace_path) {
    const string a = is_s ? "S" : "P", p_rule = cash ? "cash" : "shield", tie = reverse ? "reverse" : "label";
    bool exhaust = mode == "exhaust", brief = mode == "brief";
    Game done(b, is_s, cash, reverse);
    int64_t init_edges = done.edges;
    auto base = finish(done, 0, false);
    set<int> stops{0, 1, 4};
    if (exhaust) {
        stops.insert(16);
    } else if (brief) {
        stops.insert(done.s_ply / 8);
        stops.insert(done.s_ply / 2);
    } else {
        stops.insert(16);
        stops.insert(done.s_ply / 16);
        stops.insert(done.s_ply / 4);
        stops.insert(done.s_ply / 2);
    }
    Game live(b, is_s, cash, reverse);
    vector<Move> trace;
    int best = base.final, best_x = 0, best_s_ply = -1;
    while (live.edges) {
        if (live.shortener && stops.contains(live.s_ply)) {
            int status = live.stop();
            auto opts = candidates(live, brief || exhaust);
            if (exhaust) {
                for (int x = 1; x < int(live.live.size()); ++x)
                    if (live.slegal(x) && !opts.contains(x)) opts[x].tags = "other";
                if (int iso = live.isolated_min()) opts[iso].tags = "isolated";
            }
            for (const auto& [x, o] : opts) {
                Game branch = live;
                auto line = finish(branch, x, !trace_path.empty());
                if (x == status && line.final != base.final) throw logic_error("baseline failed common-history replay");
                cout << "reply," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ','
                     << live.s_ply << ',' << live.ply << ',' << live.history << ',' << live.bank << ','
                     << live.left << ',' << live.edges << ',' << b.label[status] << ',' << b.label[x] << ','
                     << o.tags << ',' << live.mass[x] << ',' << o.coface << ',' << o.hot << ',' << o.max_kill << ','
                     << line.s_kill << ',' << line.p_reply << ',' << line.p_bank << ',' << line.phi2 << ','
                     << line.phi8 << ',' << line.phi32 << ',' << line.final << ',' << base.final - line.final << '\n';
                if (line.final < best) {
                    best = line.final;
                    best_x = b.label[x];
                    best_s_ply = live.s_ply;
                    if (!trace_path.empty()) write_trace(trace_path + "." + a + ".best", trace, line);
                }
            }
        }
        auto m = live.policy_move();
        if (!trace_path.empty()) trace.push_back(m);
    }
    if (live.score() != base.final) throw logic_error("baseline drift");
    if (!trace_path.empty()) write_trace(trace_path + "." + a + ".base", trace, base);
    cout << "base," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ','
         << b.label.size() - 1 << ',' << b.isolated << ',' << init_edges << ',' << done.ply << ','
         << done.s_ply << ',' << base.stop_bank << ',' << base.stop_live << ',' << base.final << ','
         << best << ',' << best_x << ',' << best_s_ply << endl;
}

static void run_paired(const Kernel& b, bool is_s, bool cash, bool reverse, int at, const string& trace_path) {
    string a = is_s ? "S" : "P", p_rule = cash ? "cash" : "shield", tie = reverse ? "reverse" : "label";
    Game start(b, is_s, cash, reverse);
    vector<Move> prefix;
    while (start.edges && (!start.shortener || start.s_ply < at)) prefix.push_back(start.policy_move());
    if (!start.edges) return;
    Game ordinary = start;
    auto base = finish(ordinary, 0, !trace_path.empty());
    if (!trace_path.empty()) write_trace(trace_path + "." + a + ".base", prefix, base);
    const int first_base = start.stop();
    auto first_opts = candidates(start, false);
    if (int iso = start.isolated_min()) first_opts[iso].tags = "isolated";
    int best = base.final;
    for (const auto& [x, o] : first_opts) {
        Game first = start;
        vector<Move> head = prefix;
        head.push_back(first.play(x, true));
        int p_reply = 0;
        if (first.edges) {
            auto p = first.policy_move();
            head.push_back(p);
            p_reply = p.x;
        }
        if (!first.edges) continue;
        Game once = first;
        auto one_move = finish(once, 0, false);
        int second_base = first.stop();
        auto second_opts = candidates(first, false);
        if (int iso = first.isolated_min()) second_opts[iso].tags = "isolated";
        for (const auto& [z, oz] : second_opts) {
            Game second = first;
            auto two = finish(second, z, !trace_path.empty());
            if (z == second_base && two.final != one_move.final) throw logic_error("second common-history drift");
            if (x == first_base && z == second_base && two.final != base.final)
                throw logic_error("paired baseline drift");
            cout << "pair," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ','
                 << start.history << ',' << first.history << ',' << b.label[first_base] << ','
                 << b.label[x] << ',' << o.tags << ',' << p_reply << ',' << b.label[second_base] << ','
                 << b.label[z] << ',' << oz.tags << ',' << two.p_reply << ',' << two.s_kill << ','
                 << first.phase_score() << ',' << two.phi2 << ',' << base.final << ',' << one_move.final << ','
                 << two.final << ',' << base.final - two.final << ',' << one_move.final - two.final << ','
                 << at << '\n';
            if (two.final < best) {
                best = two.final;
                if (!trace_path.empty()) write_trace(trace_path + "." + a + ".best", head, two);
            }
        }
    }
}

static void run_adaptive(const Kernel& b, bool is_s, bool cash, bool reverse, bool local, const string& trace_path) {
    string a = is_s ? "S" : "P", p_rule = cash ? "cash" : "shield", tie = reverse ? "reverse" : "label";
    string method = local ? "phi32" : "complete";
    Game g(b, is_s, cash, reverse), baseline = g;
    auto base = finish(baseline, 0, !trace_path.empty());
    if (!trace_path.empty()) write_trace(trace_path + "." + a + ".base", {}, base);
    set<int> stops;
    int early = b.n > 3'000'000 ? 8 : 32;
    for (int i = 0; i < early; ++i) stops.insert(i);
    for (int i = early; i <= baseline.s_ply && i <= 8192; i *= 2) stops.insert(i);
    for (int q : {16, 4, 2}) stops.insert(baseline.s_ply / q);
    int old = base.final, changes = 0, checked = 0;
    vector<Move> trace;
    while (g.edges) {
        int x = 0;
        if (g.shortener && stops.contains(g.s_ply)) {
            int baseline_x = g.stop();
            auto opts = candidates(g, true);
            if (int iso = g.isolated_min()) opts[iso].tags = "isolated";
            map<int, Line> plans;
            for (const auto& [v, opt] : opts) {
                (void)opt;
                Game trial = g;
                plans[v] = finish(trial, v, false);
            }
            if (plans.at(baseline_x).final != old) throw logic_error("adaptive common-history drift");
            x = baseline_x;
            auto value = [&](const Line& l) -> int64_t { return local ? l.phi32 : l.final; };
            for (const auto& [v, l] : plans) if (value(l) < value(plans[x])) x = v;
            const auto& now = plans.at(x);
            const auto& def = plans.at(baseline_x);
            cout << "adapt," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ','
                 << method << ',' << g.s_ply << ',' << g.ply << ',' << g.history << ',' << g.bank << ','
                 << g.left << ',' << g.edges << ',' << plans.size() << ',' << b.label[baseline_x] << ','
                 << b.label[x] << ',' << opts[x].tags << ',' << def.s_kill << ',' << now.s_kill << ','
                 << def.p_reply << ',' << now.p_reply << ',' << def.p_bank << ',' << now.p_bank << ','
                 << def.phi32 << ',' << now.phi32 << ',' << old << ',' << now.final << ',' << old - now.final << '\n';
            ++checked;
            changes += x != baseline_x;
            old = now.final;
        }
        auto m = x ? g.play(x, true) : g.policy_move();
        if (!trace_path.empty()) trace.push_back(m);
    }
    if (g.score() != old) throw logic_error("adaptive final disagrees with predicted score");
    if (!trace_path.empty()) {
        Line tail = finish(g, 0, false);
        write_trace(trace_path + "." + a + ".adapt", trace, tail);
    }
    cout << "adapt-base," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ','
         << method << ',' << b.label.size() - 1 << ',' << b.isolated << ',' << checked << ',' << changes << ','
         << base.final << ',' << g.score() << ',' << base.final - g.score() << ',' << g.ply << ','
         << g.bank << ',' << g.left << endl;
}

struct BeamNode {
    Game position;
    vector<Move> prefix;
};

struct Edge {
    int final, parent, x;
    bool noncoupon;
    auto key() const { return tuple(final, noncoupon, parent, x); }
};

static void run_beam(const Kernel& b, bool is_s, bool cash, bool reverse, const string& trace_path) {
    string a = is_s ? "S" : "P", p_rule = cash ? "cash" : "shield", tie = reverse ? "reverse" : "label";
    Game start(b, is_s, cash, reverse), cb = start;
    auto baseline = finish(cb, 0, !trace_path.empty());
    if (!trace_path.empty()) write_trace(trace_path + "." + a + ".base", {}, baseline);
    vector<Move> prefix;
    if (!is_s && start.edges) prefix.push_back(start.policy_move());
    vector<BeamNode> beam;
    beam.push_back({std::move(start), std::move(prefix)});
    int best = baseline.final;
    for (int depth = 0; depth < 12; ++depth) {
        vector<Edge> branch;
        for (int i = 0; i < int(beam.size()); ++i) {
            auto& g = beam[i].position;
            if (!g.edges) {
                branch.push_back({g.score(), i, 0, false});
                continue;
            }
            auto opts = candidates(g, true);
            int coupon = g.stop();
            if (int iso = g.isolated_min()) opts[iso].tags = "isolated";
            for (const auto& [x, _] : opts) {
                Game trial = g;
                branch.push_back({finish(trial, x, false).final, i, x, x != coupon});
            }
        }
        sort(branch.begin(), branch.end(), [](const Edge& p, const Edge& q) { return p.key() < q.key(); });
        if (branch.empty() || branch.front().final > best) throw logic_error("beam lost its baseline continuation");
        vector<BeamNode> next;
        for (const auto& edge : branch) {
            BeamNode child = beam[edge.parent];
            auto& g = child.position;
            if (edge.x) {
                child.prefix.push_back(g.play(edge.x, true));
                if (g.edges) child.prefix.push_back(g.policy_move());
            }
            bool seen = any_of(next.begin(), next.end(), [&](const BeamNode& other) {
                const auto& h = other.position;
                return g.state == h.state && g.ply == h.ply && g.bank == h.bank && g.live == h.live;
            });
            if (!seen) next.push_back(std::move(child));
            if (next.size() == 4) break;
        }
        beam = std::move(next);
        best = branch.front().final;
        cout << "beam," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ',' << depth + 1
             << ',' << branch.size() << ',' << beam.size() << ',' << baseline.final << ',' << best << ','
             << baseline.final - best << ',';
        bool sep = false;
        for (const auto& m : beam.front().prefix) if (m.shortener) {
            if (sep) cout << ':';
            cout << m.x;
            sep = true;
        }
        cout << '\n';
        if (none_of(beam.begin(), beam.end(), [](const BeamNode& x) { return x.position.edges != 0; })) break;
    }
    if (!trace_path.empty()) {
        auto tail = finish(beam.front().position, 0, true);
        if (tail.final != best) throw logic_error("beam trace does not match best continuation");
        write_trace(trace_path + "." + a + ".best", beam.front().prefix, tail);
    }
}

static void run_switch(const Kernel& b, bool is_s, bool cash, bool reverse, const string& trace_path) {
    string a = is_s ? "S" : "P", p_rule = cash ? "cash" : "shield", tie = reverse ? "reverse" : "label";
    Game g(b, is_s, cash, reverse), ordinary = g;
    auto base = finish(ordinary, 0, !trace_path.empty());
    if (!trace_path.empty()) write_trace(trace_path + "." + a + ".base", {}, base);
    set<int> stops{0, 1, 4, 16, ordinary.s_ply / 16, ordinary.s_ply / 4, ordinary.s_ply / 2};
    vector<int64_t> levels;
    for (int d : {2, 4, 8, 16, 32, 64}) levels.push_back(g.edges / d);
    vector<Move> prefix;
    int best = base.final, lev = 0;
    while (g.edges) {
        if (g.shortener) {
            int old_lev = lev;
            while (lev < int(levels.size()) && g.edges <= levels[lev]) ++lev;
            if (lev != old_lev || stops.contains(g.s_ply)) {
                int first = b.label[g.stop()];
                for (auto [name, rule] : {pair{"up", 'u'}, pair{"least", 'l'}}) {
                    Game alternative = g;
                    alternative.change_s_rule(rule);
                    int other = alternative.stop();
                    auto branch = finish(alternative, other, !trace_path.empty());
                    cout << "switch," << b.n << ',' << b.B << ',' << a << ',' << p_rule << ',' << tie << ','
                         << name << ',' << g.s_ply << ',' << g.ply << ',' << g.history << ',' << g.bank << ','
                         << g.left << ',' << g.edges << ',' << first << ',' << b.label[other] << ','
                         << branch.s_kill << ',' << branch.p_reply << ',' << branch.p_bank << ','
                         << base.final << ',' << branch.final << ',' << base.final - branch.final << '\n';
                    if (branch.final < best) {
                        best = branch.final;
                        if (!trace_path.empty()) write_trace(trace_path + "." + a + ".best", prefix, branch);
                    }
                }
            }
        }
        auto m = g.policy_move();
        if (!trace_path.empty()) prefix.push_back(m);
    }
}

int main(int argc, char** argv) try {
    if (argc < 7 || argc > 8)
        throw invalid_argument("replies N auto|B P|S|both shield|cash label|reverse standard|brief|exhaust|paired[turn]|improve|local|beam|switch [trace-prefix]");
    int n = stoi(argv[1]);
    string bc = argv[2], a = argv[3], p = argv[4], t = argv[5], mode = argv[6];
    int B = bc == "auto" ? int(log(log(n))) : stoi(bc);
    if (n < 9 || n > 10'000'000 || B < 2 || B > 3 || (a != "P" && a != "S" && a != "both") ||
        (p != "shield" && p != "cash") || (t != "label" && t != "reverse") ||
        (mode != "brief" && mode != "standard" && mode != "exhaust" && !mode.starts_with("paired") &&
         mode != "improve" && mode != "local" && mode != "beam" && mode != "switch"))
        throw invalid_argument("invalid reply-search arguments");
    Kernel b(n, B);
    string trace = argc == 8 ? argv[7] : "";
    auto start = [&](bool s) {
        if (mode.starts_with("paired"))
            run_paired(b, s, p == "cash", t == "reverse", mode.size() == 6 ? 0 : stoi(mode.substr(6)), trace);
        else if (mode == "improve" || mode == "local")
            run_adaptive(b, s, p == "cash", t == "reverse", mode == "local", trace);
        else if (mode == "beam") run_beam(b, s, p == "cash", t == "reverse", trace);
        else if (mode == "switch") run_switch(b, s, p == "cash", t == "reverse", trace);
        else run(b, s, p == "cash", t == "reverse", mode, trace);
    };
    if (a == "P" || a == "both") start(false);
    if (a == "S" || a == "both") start(true);
} catch (const exception& e) {
    cerr << e.what() << '\n';
    return 2;
}
