#include "game.hpp"

#include <fstream>
#include <iostream>
#include <sstream>

static void run(int n, int B, const string& p, const string& t, const string& trace, int prefix, int coupon, int alternate) {
    ifstream in(trace);
    if (!in) throw invalid_argument("cannot open common-history trace");
    char who;
    if (!(in >> who) || (who != 'P' && who != 'S')) throw invalid_argument("trace lacks starter");
    const char starter = who;
    in.seekg(0);
    Kernel board(n, B);
    Game base(board, who == 'S', p == "cash", t == "reverse");
    for (int i = 0; i < prefix; ++i) {
        string line;
        if (!getline(in, line)) throw invalid_argument("history ended before fork");
        istringstream row(line);
        int x, removed, left, bank;
        int64_t edges;
        char sep;
        if (!(row >> who >> sep >> x >> sep >> removed >> sep >> left >> sep >> bank >> sep >> edges))
            throw invalid_argument("invalid history row");
        auto m = base.play(board.index.at(x));
        if (m.shortener != (who == 'S') || m.removed != removed || m.live != left || m.bank != bank || m.edges != edges)
            throw logic_error("shared history mismatch");
    }
    if (!base.shortener || coupon != board.label[base.stop()] || !board.index.at(alternate))
        throw invalid_argument("not the requested S fork");
    for (auto [name, rule] : {pair{"coupon", 'c'}, pair{"up", 'u'}, pair{"least", 'l'}}) {
        Game c = base, r = base;
        c.change_s_rule(rule);
        r.change_s_rule(rule);
        auto control = finish(c, board.index.at(coupon), false), reply = finish(r, board.index.at(alternate), false);
        cout << n << ',' << B << ',' << starter << ',' << p << ',' << t << ',' << prefix << ',' << base.history << ','
             << coupon << ',' << alternate << ',' << name << ',' << control.final << ',' << reply.final << ','
             << control.final - reply.final << '\n';
    }
}

int main(int argc, char** argv) try {
    if (argc != 9) throw invalid_argument("follow N B shield|cash label|reverse trace prefix-plies coupon alternate");
    run(stoi(argv[1]), stoi(argv[2]), argv[3], argv[4], argv[5], stoi(argv[6]), stoi(argv[7]), stoi(argv[8]));
} catch (const exception& e) {
    cerr << e.what() << '\n';
    return 2;
}
