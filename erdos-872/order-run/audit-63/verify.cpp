#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <deque>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

using Word = std::uint64_t;
using Set = unsigned __int128;
constexpr Set one(int i) { return Set{1} << i; }
int indexOf(Set x) {
    return Word(x) ? std::countr_zero(Word(x)) : 64 + std::countr_zero(Word(x >> 64));
}
int pop(Set x) { return std::popcount(Word(x)) + std::popcount(Word(x >> 64)); }
int take(Set& x) { int i = indexOf(x); x &= x - 1; return i; }
int tip(int j) { return 1 << (j - 1); }
constexpr int ports = 31;

struct Step {
    int id = -1, neutral = 0, erase = 0;
};

struct Fringe {
    std::vector<int> parts;
    int contact, lower = 0, upper = 0, used = 0;
    std::array<Step, 37> edits;
    std::vector<Step> plays;
};

struct Interface {
    int neighbours[7]{}, meets[7]{}, hits[7]{}, independent[64]{};
    std::map<std::pair<int,std::vector<int>>,int> ids;
    std::deque<Fringe> states;

    Interface() {
        for (int i = 1; i <= 6; ++i)
            for (int j = 1; j <= 6; ++j) {
                if (!(j % i) || !(i % j)) neighbours[i] |= tip(j);
                if (j >= 2 && !(i % j)) {
                    meets[i] |= tip(j) >> 1;
                    hits[j] |= tip(i);
                }
            }
        for (int m = 1; m < 64; ++m) {
            int i = 1 + std::countr_zero(unsigned(m));
            independent[m] = std::max(independent[m ^ tip(i)], 1 + independent[m & ~neighbours[i]]);
        }
    }

    Step intern(const std::vector<int>& pieces, int live) {
        std::vector<int> split;
        int neutral = 0, contact = 0;
        for (int piece : pieces) {
            while (piece) {
                int part = piece & -piece, touch = 0;
                bool clique = true;
                for (int todo = part; todo; ) {
                    int j = 1 + std::countr_zero(unsigned(todo));
                    int more = piece & neighbours[j] & ~part;
                    part |= more;
                    todo = (todo ^ tip(j)) | more;
                    touch |= meets[j] & live;
                }
                for (int j = 1; j <= 6; ++j)
                    if ((part & tip(j)) && (part & ~neighbours[j])) clique = false;
                if (clique && !touch) ++neutral;
                else {
                    split.push_back(part);
                    contact |= touch;
                }
                piece ^= part;
            }
        }
        std::sort(split.begin(), split.end());
        if (states.size() >= (1u << 30) - 1) throw std::overflow_error("fringe index exhausted");
        auto [it, fresh] = ids.emplace(std::make_pair(contact, split), int(states.size()));
        if (fresh) {
            auto& f = states.emplace_back();
            f.parts = std::move(split);
            f.contact = contact;
            for (int part : f.parts) {
                f.upper += independent[part];
                int taken = 0;
                for (int j = 1; j <= 6; ++j) {
                    if (!(part & tip(j)) || (taken & neighbours[j]) || (f.used & meets[j])) continue;
                    ++f.lower;
                    f.used |= contact & meets[j];
                    taken |= part & neighbours[j];
                }
            }
        }
        return {it->second, neutral};
    }

    Step edit(Fringe& f, int i, Set left) {
        int contact = f.contact & int(left & ports);
        assert(contact != f.contact);
        bool acted = i < 5 && (f.contact & (1 << i));
        Step& out = f.edits[acted ? i + 32 : contact];
        if (out.id < 0) {
            auto parts = f.parts;
            if (acted) for (int& m : parts) m &= ~hits[i+2];
            out = intern(parts, contact);
        }
        return out;
    }

    void expand(Fringe& f) {
        if (f.parts.empty() || !f.plays.empty()) return;
        for (int a = 0; a < int(f.parts.size()); ++a) {
            int part = f.parts[a];
            if (a && part == f.parts[a-1]) continue;
            for (int j = 1; j <= 6; ++j) if (part & tip(j)) {
                auto copy = f.parts;
                copy[a] &= ~neighbours[j];
                int lost = f.contact & meets[j];
                auto step = intern(copy, f.contact ^ lost);
                step.erase = lost;
                f.plays.push_back(step);
            }
        }
    }
};

struct Record {
    Word a, b;
    std::uint32_t tag;
    std::int16_t low, high;
};

struct Game {
    Interface automaton;
    Step initial;
    Set full = 0, bottom = 0, closed[128]{}, chains[128]{};
    int size = 0;
    std::array<std::vector<int>,2> priority;
    std::vector<Record> table;
    Word nodes = 0;

    Game(int n, int bits) : table(Word{1} << bits) {
        std::vector<int> tail, value;
        std::array<bool,201> outside{};
        for (int p = 7; p <= n; ++p) {
            bool prime = true;
            for (int d = 2; d*d <= p; ++d) if (!(p % d)) prime = false;
            if (!prime || n / p > 6) continue;
            tail.push_back((1 << (n / p)) - 1);
            for (int x = p; x <= n; x += p) outside[x] = true;
        }
        for (int x = 2; x <= n; ++x) if (!outside[x]) value.push_back(x);
        size = int(value.size());
        if (size >= 128) throw std::logic_error("main board too large");
        full = one(size) - 1;
        initial = automaton.intern(tail, int(full & ports));
        std::vector<int> pressure(size);
        for (int i = 0; i < size; ++i) {
            int x = value[i];
            if (2*x <= n) bottom |= one(i);
            for (int j = 0; j < size; ++j) {
                int y = value[j];
                if (!(x % y) || !(y % x)) closed[i] |= one(j);
                if ((x >> std::countr_zero(unsigned(x))) == (y >> std::countr_zero(unsigned(y))))
                    chains[i] |= one(j);
                if (y < x && !(x % y)) pressure[i] += (n/y) * (n/y);
            }
            pressure[i] -= n / x;
        }
        for (int maximize : {0,1}) {
            auto& order = priority[maximize];
            order.resize(size);
            std::iota(order.begin(),order.end(),0);
            if (maximize)
                std::sort(order.begin(),order.end(),[&](int i,int j) {
                    return std::pair(pressure[i],i) > std::pair(pressure[j],j);
                });
        }
    }

    int simplify(Set& live, int contact) const {
        int freed = 0;
        Set alone = live & ~bottom & ~Set(contact);
        for (Set scan = live & bottom; scan;) {
            int i = take(scan);
            Set group = closed[i] & live;
            alone &= ~group;
            if (group & contact) continue;
            Set rest = group ^ one(i);
            while (rest && (closed[indexOf(rest)] & live) == group) rest &= rest-1;
            if (!rest) {
                live ^= group;
                scan &= ~group;
                ++freed;
            }
        }
        live ^= alone;
        return freed + pop(alone);
    }

    int search(Set live, int id, int neutral, int turn, int alpha, int beta) {
        ++nodes;
        auto& f = automaton.states[id];
        neutral += simplify(live, f.contact);
        if (!live && !f.upper) return turn * neutral;
        int pass = neutral & 1;
        int credit = turn * (neutral - pass);
        alpha -= credit;
        beta -= credit;
        Word a = Word(live), b = Word(live >> 64);
        std::uint32_t tag = 4u * (id+1) + 2u * pass + (turn > 0);
        Word hash = a * 0x9e3779b97f4a7c15ULL + std::rotl(b * 0xd6e8feb86659fd93ULL,21);
        hash = (hash ^ (hash >> 31) ^ tag) * 0xa24baed4963ee407ULL;
        Record& rec = table[(hash ^ (hash >> 32)) & (table.size()-1)];
        int lo, hi;
        if (rec.tag == tag && rec.a == a && rec.b == b) {
            lo = rec.low;
            hi = rec.high;
        } else {
            int least = f.lower + pass, most = f.upper + pass;
            Set used = f.used, uncovered = live;
            for (Set bits = live; bits;) {
                int i = 127 - (Word(bits >> 64) ? std::countl_zero(Word(bits >> 64))
                                                : 64 + std::countl_zero(Word(bits)));
                bits ^= one(i);
                Set block = closed[i] & live;
                if (!(one(i) & f.contact) && !(block & used)) { ++least; used |= block; }
                if (uncovered & one(i)) { ++most; uncovered &= ~chains[i]; }
            }
            lo = turn > 0 ? least : -most;
            hi = turn > 0 ? most : -least;
        }
        if (lo == hi || lo >= beta) return credit + lo;
        if (hi <= alpha) return credit + hi;
        int start = std::max(alpha,lo), stop = std::min(beta,hi);
        int best = -1000;
        auto consider = [&](Set left, int next, int count) {
            int score = turn - search(left, next, count, -turn, turn-stop, turn-std::max(best,start));
            best = std::max(best,score);
            return best >= stop;
        };
        for (int i : priority[turn > 0]) if (live & one(i)) {
            Set left = live & ~closed[i];
            Step e = (f.contact & closed[i]) ? automaton.edit(f, i, left) : Step{id,0};
            if (consider(left, e.id, pass + e.neutral)) break;
        }
        if (best < stop) {
            automaton.expand(f);
            for (auto e : f.plays)
                if (consider(live & ~Set(e.erase), e.id, pass + e.neutral)) break;
        }
        if (best < stop && pass) consider(live, id, 0);
        if (best <= start) hi = std::min(hi,best);
        else if (best >= stop) lo = std::max(lo,best);
        else lo = hi = best;
        assert(lo <= hi);
        rec = {a,b,tag,std::int16_t(lo),std::int16_t(hi)};
        return credit + best;
    }

    int solve(int turn, int estimate) {
        int lower = -201, upper = 201, value = turn * estimate;
        while (lower < upper) {
            int cut = std::max(value,lower+1);
            value = search(full,initial.id,initial.neutral,turn,cut-1,cut);
            if (value < cut) upper = value;
            else lower = value;
        }
        return turn * value;
    }
};

int main(int argc, char** argv) {
    if (argc < 3 || argc > 4) throw std::invalid_argument("verify FIRST LAST [CACHE_BITS]");
    int first = std::stoi(argv[1]), last = std::stoi(argv[2]);
    int bits = argc == 4 ? std::stoi(argv[3]) : 21;
    if (first < 1 || first > last || last > 200 || bits < 0 || bits > 28)
        throw std::invalid_argument("require 1 <= FIRST <= LAST <= 200 and 0 <= CACHE_BITS <= 28");
    std::cout << "n,L,S,nodes,states,seconds\n";
    for (int n = first; n <= last; ++n) {
        auto start = std::chrono::steady_clock::now();
        Game game(n,bits);
        int l = game.solve(1, (345*n+500)/1000);
        int s = game.solve(-1, (285*n+500)/1000);
        std::chrono::duration<double> dt = std::chrono::steady_clock::now()-start;
        std::cout << n << ',' << l << ',' << s << ',' << game.nodes << ','
                  << game.automaton.states.size() << ',' << dt.count() << std::endl;
    }
    return 0;
}
