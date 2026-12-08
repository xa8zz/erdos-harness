#define main unrestricted_cli
#include "../solve.cpp"
#undef main

template<class Mask> struct MinimalSolver : Solver<Mask> {
    using Base = Solver<Mask>;
    struct Entry {
        Mask board;
        short lo, hi;
        unsigned char flags = 0;
    };
    std::vector<Entry> memo;
    u64 visited = 0;

    MinimalSolver(int m, int lg): Base(m, 0), memo(std::size_t(1) << lg) {}

    int strip_cliques(Mask& board) const {
        int count = 0;
        for (Mask work = board; work;) {
            int i = first(work);
            Mask part = this->nb[i] & board;
            bool clique = true;
            for (Mask rest = part & ~this->bit[i]; rest; rest &= rest - 1)
                if ((this->nb[first(rest)] & board) != part) { clique = false; break; }
            if (clique) {
                work &= ~part;
                board &= ~part;
                ++count;
            } else work &= work - 1;
        }
        return count;
    }

    int draft(Mask m, int neutral, bool s, bool restricted) const {
        int base = neutral;
        std::vector<int> spreads;
        for (Mask left = m; left;) {
            int i = first(left);
            Mask adjacent = (this->nb[i] & m) & ~this->bit[i];
            if (!adjacent) throw std::logic_error("unstripped clique");
            Mask c = (this->nb[first(adjacent)] | this->nb[i]) & m;
            int lowest_part = 0, smallest = 256, high = 0;
            for (Mask undone = c; undone;) {
                int j = first(undone);
                Mask open = (this->nb[j] & m) & ~this->bit[j];
                if (open & ~c) return -1;
                Mask part = c & ~open;
                if (part & ~undone) return -1;
                for (Mask a = part & ~this->bit[j]; a; a &= a - 1) {
                    int z = first(a);
                    if (((this->nb[z] & m) & ~this->bit[z]) != open) return -1;
                }
                int size = count(part);
                if (!(this->down[j] & c)) {
                    if (lowest_part) return -1;
                    lowest_part = size;
                }
                smallest = std::min(smallest, size);
                high = std::max(high, size);
                undone &= ~part;
            }
            if (!lowest_part) throw std::logic_error("multipartite component without a minimal part");
            int low = restricted ? lowest_part : smallest;
            base += low;
            spreads.push_back(high - low);
            left &= ~c;
        }
        std::sort(spreads.begin(), spreads.end(), std::greater<>());
        for (std::size_t j = s; j < spreads.size(); j += 2) base += spreads[j];
        return base;
    }

    bool at_least(Mask m, int pass, bool s, int k, bool restricted = true) {
        ++visited;
        pass += strip_cliques(m);
        k -= pass & ~1;
        pass &= 1;
        if (!m) return pass >= k;
        if (k <= pass + 1) return true;
        if (k > pass + count(m)) return false;

        auto [key, reps] = this->canonical(m);
        unsigned char flags = 1 + 2 * s + pass + 4 * restricted;
        auto& row = memo[mix(hash_mask(key) + flags) & (memo.size() - 1)];
        auto matches = [&] { return row.flags == flags && row.board == key; };
        int lo, hi;
        if (matches()) {
            lo = row.lo; hi = row.hi;
        } else {
            int exact = draft(key, pass, s, restricted);
            if (exact >= 0) lo = hi = exact;
            else {
                Mask used = 0, tails = 0;
                int packing = 0;
                for (int i : this->order_pack) if (key & this->bit[i]) {
                    Mask c = this->nb[i] & key;
                    if (!(c & used)) { ++packing; used |= c; }
                }
                for (auto band : this->degree_masks) for (auto a = band & key; a; a &= a - 1) {
                    int i = first(a);
                    Mask predecessors = this->down[i] & tails;
                    if (predecessors) tails &= ~this->bit[first(predecessors)];
                    tails |= this->bit[i];
                }
                lo = pass + packing;
                hi = pass + count(tails);
            }
        }
        bool yes;
        if (k <= lo) yes = true;
        else if (k > hi) yes = false;
        else {
            yes = s;
            std::array<Mask, 64> false_twins;
            u64 seen = 0;
            for (int i : (s ? this->order_s : this->order_p)) if (reps & this->bit[i]) {
                if (s && restricted && (key & this->down[i])) continue;
                Mask open = (this->nb[i] & key) & ~this->bit[i];
                unsigned j = hash_mask(open) & 63;
                if (((seen >> j) & 1) && false_twins[j] == open) continue;
                false_twins[j] = open;
                seen |= u64(1) << j;
                bool child = at_least(key & ~this->nb[i], pass, !s, k - 1, restricted);
                if (child != s) { yes = child; break; }
            }
            if (yes == s && pass) yes = at_least(key, 0, !s, k - 1, restricted);
        }
        if (yes) lo = std::max(lo, k); else hi = std::min(hi, k - 1);
        if (matches()) { lo = std::max<int>(lo, row.lo); hi = std::min<int>(hi, row.hi); }
        if (lo > hi) throw std::logic_error("inconsistent minimax interval");
        row = {key, short(lo), short(hi), flags};
        return yes;
    }

    bool local_at_least(Mask m, int pass, int k) {
        if (!m && !pass) return k <= 0;
        auto [key, reps] = this->canonical(m);
        for (int i : this->order_s) {
            if (!(reps & this->bit[i]) || (key & this->down[i])) continue;
            if (!at_least(key & ~this->nb[i], pass, false, k - 1, false)) return false;
        }
        return !pass || at_least(key, pass - 1, false, k - 1, false);
    }

    int value(Mask m, int pass, bool s) {
        int lo = 0, hi = pass + count(m);
        while (lo < hi) {
            int k = (lo + hi + 1) / 2;
            if (at_least(m, pass, s, k)) lo = k; else hi = k - 1;
        }
        return lo;
    }

    int index(unsigned p) const {
        auto it = std::find_if(this->v.begin(), this->v.end(), [p](auto a) { return a.polynomial == p; });
        if (it != this->v.end()) return it - this->v.begin();
        if (std::find(this->isolates.begin(), this->isolates.end(), p) != this->isolates.end()) return -1;
        throw std::invalid_argument("polynomial outside the board");
    }

    std::pair<Mask, int> after_opening(unsigned p, bool s) const {
        int neutral = this->isolates.size();
        if (!p) return {this->all, neutral};
        int i = index(p);
        if (i < 0) return {this->all, neutral - 1};
        if (s && this->down[i]) throw std::invalid_argument("Shortener opening is not minimal");
        return {this->all & ~this->nb[i], neutral};
    }

    int restricted_cli(int m, std::string mode, bool s, unsigned p, int k) {
        if (mode == "positions") {
            for (std::string line; std::getline(std::cin, line);) {
                std::istringstream in(line);
                char side;
                int neutral;
                if (!(in >> side >> neutral) || (side != 'P' && side != 'S') || neutral < 0)
                    throw std::invalid_argument("expected SIDE NEUTRAL POLYNOMIAL...");
                Mask board = 0;
                std::vector<unsigned> seen;
                for (unsigned q; in >> q;) {
                    if (std::find(seen.begin(), seen.end(), q) != seen.end())
                        throw std::invalid_argument("duplicate polynomial");
                    seen.push_back(q);
                    int i = index(q);
                    if (i >= 0) board |= this->bit[i]; else ++neutral;
                }
                if (!in.eof()) throw std::invalid_argument("invalid polynomial ID");
                std::cout << value(board, neutral, side == 'S') << '\n';
            }
        } else if (mode == "openings") {
            std::vector<std::pair<unsigned, int>> opens;
            for (int i = 0; i < this->n; ++i) if (!s || !this->down[i])
                opens.emplace_back(this->v[i].polynomial, this->v[i].orbit);
            for (auto q : this->isolates) opens.emplace_back(q, -1);
            std::sort(opens.begin(), opens.end());
            std::vector<std::pair<int, int>> by_orbit;
            for (auto [q, o] : opens) {
                auto it = std::find_if(by_orbit.begin(), by_orbit.end(), [o](auto a) { return a.first == o; });
                int length;
                if (it == by_orbit.end()) {
                    auto [board, neutral] = after_opening(q, s);
                    length = 1 + value(board, neutral, !s);
                    by_orbit.emplace_back(o, length);
                } else length = it->second;
                std::cout << m << ',' << (s ? 'S' : 'P') << ',' << q << ',' << length << ',' << visited << std::endl;
            }
        } else {
            auto [board, neutral] = after_opening(p, s);
            const int move = p != 0;
            const bool turn = s ^ move;
            std::cout << m << ',' << (s ? 'S' : 'P') << ',' << p << ',';
            if (mode == "threshold")
                std::cout << k << ',' << at_least(board, neutral, turn, k - move);
            else if (mode == "local-threshold") {
                if (!turn) throw std::invalid_argument("local threshold needs S to play next");
                std::cout << k << ',' << local_at_least(board, neutral, k - move);
            }
            else if (mode == "value")
                std::cout << move + value(board, neutral, turn);
            else throw std::invalid_argument("unknown mode");
            std::cout << ',' << visited << '\n';
        }
        return 0;
    }
};

int main(int argc, char** argv) try {
    if (argc < 4 || argc > 7) throw std::invalid_argument(
        "solve_minimal DEGREE (value|threshold|local-threshold|openings|positions) (P|S) [OPENING=0] [THRESHOLD=0] [TT_LOG2=20]");
    int m = std::stoi(argv[1]), p = argc > 4 ? std::stoi(argv[4]) : 0;
    int k = argc > 5 ? std::stoi(argv[5]) : 0, lg = argc > 6 ? std::stoi(argv[6]) : 20;
    std::string side = argv[3];
    if (m < 1 || m > 7 || p < 0 || (side != "S" && side != "P") || lg < 0 || lg > 27)
        throw std::invalid_argument("degree, opening, side or table size outside supported range");
    if (m < 7) return MinimalSolver<u128>(m, lg).restricted_cli(m, argv[2], side == "S", p, k);
    return MinimalSolver<Wide>(m, lg).restricted_cli(m, argv[2], side == "S", p, k);
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 2;
}
