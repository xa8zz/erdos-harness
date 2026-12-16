#define A3_WIDE
#define main a3_entry
#include "../a3-empirical/exact.cpp"
#undef main
#define main verifier_entry
#include "verify.cpp"
#undef main

std::size_t compare(Solver& solver, Game& game, const std::vector<int>& labels) {
    unsigned n = labels.size();
    std::vector<unsigned> block(n);
    std::vector<U> translate(n);
    std::vector<int> body(solver.n+1,-1), group(solver.n+1);
    int next = 0;
    for (int x = 2; x <= solver.n; ++x) {
        int q = x;
        for (int j = 2; j*j <= q; ++j) while (!(q%j)) q /= j;
        if (q >= 7 && 7*q > solver.n) group[x] = q;
        else body[x] = next++;
    }
    if (next != game.size) throw std::logic_error("wrong body size");
    for (unsigned j = 0; j < n; ++j) {
        auto at = std::find(solver.value.begin(),solver.value.end(),labels[j]);
        if (at == solver.value.end()) throw std::logic_error("missing vertex");
        translate[j] = bit(at - solver.value.begin());
        for (unsigned k = 0; k < n; ++k)
            if (!(labels[k] % labels[j]) || !(labels[j] % labels[k]))
                block[j] |= 1u << k;
    }
    std::vector<std::array<int,8>> length(1u << n);
    for (unsigned mask = 0; mask < length.size(); ++mask) {
        U board;
        Set mainboard = 0;
        std::vector<int> fringe(solver.n+1);
        for (unsigned j = 0; j < n; ++j) if (mask >> j & 1) {
            board |= translate[j];
            int x = labels[j];
            if (group[x]) fringe[group[x]] |= 1 << (x / group[x] - 1);
            else mainboard |= one(body[x]);
        }
        auto state = game.automaton.intern(fringe, int(mainboard & 31));
        for (int isolates = 0; isolates <= 3; ++isolates) {
            for (int s : {0,1}) {
                int slot = 2 * isolates + s;
                int v = s ? 999 : 0;
                auto consider = [&](int child) {
                    v = s ? std::min(v,1+child) : std::max(v,1+child);
                };
                if (!isolates && !mask) v = 0;
                if (isolates) consider(length[mask][(slot-2)^1]);
                for (unsigned j = 0; j < n; ++j)
                    if (mask >> j & 1) consider(length[mask & ~block[j]][slot^1]);
                length[mask][slot] = v;
                if (!solver.at_least(board,isolates,s,v) || solver.at_least(board,isolates,s,v+1)) {
                    std::cerr << "mask " << mask << " isolates " << isolates
                              << " turn " << s << " expected " << v << '\n';
                    throw std::logic_error("inconsistent A3 threshold");
                }
                int side = s ? -1 : 1;
                int got = side * game.search(mainboard,state.id,state.neutral+isolates,side,-256,256);
                if (got != v) {
                    std::cerr << "mask " << mask << " isolates " << isolates
                              << " turn " << s << " expected " << v << " got " << got << '\n';
                    throw std::logic_error("inconsistent fringe value");
                }
            }
        }
    }
    return length.size()*8;
}

int main() {
    Solver a3(200,17), small(42,14);
    Game game(200,17), reduced(42,14);
    std::size_t tests = 0;
    tests += compare(small,reduced,{2,3,4,5,6,7,9,12,14,18,21,24,28,30,35,42});
    tests += compare(a3,game,{2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18});
    tests += compare(a3,game,{2,3,5,7,14,17,19,34,38,51,57,68,76,85,95,102,114});
    tests += compare(a3,game,{12,24,36,48,60,72,84,96,108,120,132,144,156,168,180,192});
    tests += compare(a3,game,{2,3,4,17,34,51,68,85,102,119,136,153,170,187,191,199});
    tests += compare(a3,game,{19,23,29,31,37,38,46,58,62,74,57,69,87,93,111,115});
    tests += compare(a3,game,{2,3,4,5,6,29,31,58,62,87,93,116,124,145,174,186});
    std::cout << tests << " values checked: A3 thresholds and independent negamax\n";
}
