#include "curves.hpp"
#include "flat_map.hpp"

#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>

struct Group { int start, width, copies; };
struct Board {
    int n, depth;
    std::int64_t pendant;
    std::vector<std::int64_t> values;
    std::vector<Group> groups;
    std::vector<std::vector<int>> swaps;
    static Board read() {
        Board out;
        int g, perms;
        if (!(std::cin >> out.n >> out.pendant >> out.depth >> g >> perms)) throw std::invalid_argument("board header missing");
        out.values.resize(out.n);
        for (auto& x : out.values) std::cin >> x;
        for (int j = 0; j < g; ++j) {
            Group group;
            std::cin >> group.start >> group.width >> group.copies;
            out.groups.push_back(group);
        }
        for (int j = 0; j < perms; ++j) {
            std::vector<int> mapping(out.n);
            for (int& x : mapping) std::cin >> x;
            out.swaps.push_back(std::move(mapping));
        }
        if (!std::cin) throw std::invalid_argument("incomplete board");
        return out;
    }
};

template<int K> class Solver {
    using Mask = Bits<K>;
    struct Hash { size_t operator()(const Mask& m) const { return m.hash(); } };
    struct CacheRecord {
        Stored mean, temperature;
        std::uint32_t left, right;
        unsigned short left_n, right_n;
    };
    struct PackedSegment {
        Stored begin, b;
        signed char k;
    };
    Board board;
    std::vector<Mask> bit, up, down, closed;
    Mask fixed, full, root;
    std::vector<int> fiber_starts, fiber_widths;
    std::vector<std::vector<int>> cofactor_ids;
    std::vector<unsigned> fiber_templates;
    std::vector<int> fiber_slot_order;
    std::vector<std::vector<unsigned>> local_to_global;
    std::unordered_map<unsigned,int> need_type;
    struct Pattern {
        unsigned mask;
        std::vector<unsigned short> within;
        std::vector<Mask> links;
    };
    struct PatternSignature {
        std::vector<u64> words;
        bool operator==(const PatternSignature&) const=default;
    };
    struct PatternHash {
        size_t operator()(const PatternSignature& s) const {
            u64 h=0;
            for (auto x:s.words) h=mix(h^x);
            return h;
        }
    };
    std::vector<Pattern> patterns;
    mutable std::unordered_map<Mask,std::unordered_map<unsigned,unsigned>,Hash> normalized_patterns;
    bool color_fibers=false;
    bool dynamic_fibers = false;
    std::unordered_map<Mask, CacheRecord, Hash> table;
    FlatMap<Mask,std::pair<Stored,Stored>> summaries;
    std::vector<PackedSegment> segments;
    u64 calls = 0;
    bool print_progress = false;
    bool components(Mask m, std::vector<Mask>& result) const {
        Mask remaining = m;
        while (remaining) {
            Mask component = bit[remaining.first()], work = component;
            while (work) {
                auto more = (closed[work.pop()] & remaining) & ~component;
                component |= more;
                work |= more;
            }
            remaining &= ~component;
            result.push_back(component);
        }
        return result.size()>1;
    }

public:
    explicit Solver(Board b, bool progress = false) : board(std::move(b)), print_progress(progress) {
        if (board.n+1 > 64*K) throw std::invalid_argument("board too wide");
        bit.resize(board.n+1);
        up.resize(board.n+1);
        down.resize(board.n+1);
        closed.resize(board.n+1);
        fixed = ~Mask{};
        for (int i = 0; i < board.n; ++i) {
            bit[i].add(i);
            full.add(i);
            if (board.values[i] == 1) root.add(i);
            for (int j = 0; j < board.n; ++j) {
                if (board.values[i] % board.values[j] == 0) down[i].add(j);
                if (board.values[j] % board.values[i] == 0) up[i].add(j);
            }
            closed[i] = up[i] | down[i];
        }
        bit[board.n].add(board.n);
        up[board.n] = down[board.n] = closed[board.n] = bit[board.n];
        for (auto g : board.groups) {
            if (g.width >= 32) throw std::invalid_argument("fiber width exceeds 31; not solved");
            for (int i = 0; i < g.width*g.copies; ++i) fixed &= ~bit[g.start+i];
        }
        if (!board.groups.empty()) {
            std::map<std::int64_t,int> lookup;
            for (auto g : board.groups) for (int j=0; j<g.copies; ++j) {
                int start=g.start+j*g.width;
                fiber_starts.push_back(start);
                fiber_widths.push_back(g.width);
                std::vector<int> ids;
                for (int k=0;k<g.width;++k) {
                    auto value=board.values[start+k]/board.values[start];
                    auto [it,inserted]=lookup.emplace(value,lookup.size());
                    ids.push_back(it->second);
                }
                cofactor_ids.push_back(std::move(ids));
            }
            if (lookup.size()<32) {
                dynamic_fibers=true;
                for (const auto& ids : cofactor_ids) {
                    unsigned mask=0;
                    for (int i:ids) mask |= 1u<<i;
                    fiber_templates.push_back(mask);
                }
                fiber_slot_order.resize(fiber_starts.size());
                std::iota(fiber_slot_order.begin(),fiber_slot_order.end(),0);
                std::stable_sort(fiber_slot_order.begin(),fiber_slot_order.end(),[&](int a,int b) {
                    return fiber_widths[a]<fiber_widths[b];
                });
                for (unsigned j=0;j<fiber_slot_order.size();++j) {
                    int slot=fiber_slot_order[j];
                    if (j && (fiber_templates[fiber_slot_order[j-1]]&~fiber_templates[slot]))
                        throw std::logic_error("non-nested high-prime templates");
                }
                for (unsigned j=0;j<fiber_starts.size();++j) {
                    if (fiber_widths[j]>16) { dynamic_fibers=false; break; }
                    std::vector<unsigned> map(1u<<fiber_widths[j]);
                    for (unsigned k=1;k<map.size();++k)
                        map[k]=map[k&(k-1)]|(1u<<cofactor_ids[j][std::countr_zero(k)]);
                    local_to_global.push_back(std::move(map));
                }
                if (dynamic_fibers) for (int slot:fiber_slot_order)
                    for (auto pat:local_to_global[slot]) need_type.try_emplace(pat,fiber_widths[slot]);
                color_fibers=dynamic_fibers && need_type.size()<=2048;
                if (color_fibers) {
                    for (auto [mask,need]:need_type) {
                        if (!mask) continue;
                        Pattern pattern{mask,{},{}};
                        std::vector<std::int64_t> selected;
                        for (auto [value,id]:lookup) if ((mask>>id)&1) selected.push_back(value);
                        for (auto value:selected) {
                            unsigned short rel=0;
                            for (unsigned k=0;k<selected.size();++k) if (value%selected[k]==0)
                                rel|=1u<<k;
                            pattern.within.push_back(rel);
                            Mask links;
                            for (int i=0;i<board.n;++i) if (fixed.has(i) && value%board.values[i]==0)
                                links.add(i);
                            pattern.links.push_back(links);
                        }
                        patterns.push_back(std::move(pattern));
                    }
                    std::sort(patterns.begin(),patterns.end(),[&](const auto& a,const auto& b) {
                        return std::pair(need_type.at(a.mask),a.mask)<std::pair(need_type.at(b.mask),b.mask);
                    });
                }
            }
        }
    }

    Mask canonical_fibers(Mask m) const {
        if (dynamic_fibers) {
            Mask core=m&fixed;
            auto norm=normalized_patterns.find(core);
            if (color_fibers && norm==normalized_patterns.end()) {
                std::unordered_map<PatternSignature,unsigned,PatternHash> best;
                std::unordered_map<unsigned,unsigned> replacement;
                for (const auto& pat:patterns) {
                    PatternSignature signature;
                    for (unsigned k=0;k<pat.within.size();++k) {
                        signature.words.push_back(pat.within[k]);
                        auto active=pat.links[k]&core;
                        for (auto word:active.words) signature.words.push_back(word);
                    }
                    auto [it,_]=best.try_emplace(std::move(signature),pat.mask);
                    replacement.emplace(pat.mask,it->second);
                }
                norm=normalized_patterns.emplace(core,std::move(replacement)).first;
            }
            std::vector<std::pair<int,unsigned>> pats;
            for (unsigned j=0;j<fiber_starts.size();++j) {
                unsigned local=m.slice(fiber_starts[j],fiber_widths[j]), global=local_to_global[j][local];
                if (global) {
                    if (color_fibers) global=norm->second.at(global);
                    pats.emplace_back(need_type.at(global),global);
                }
            }
            // These slot templates are nested by arithmetic cofactor budget.
            // Place each live fiber into the smallest adequate free template.
            std::sort(pats.begin(),pats.end());
            Mask result=core;
            unsigned cursor=0;
            for (auto [need,pat]:pats) {
                while (cursor<fiber_slot_order.size() && fiber_widths[fiber_slot_order[cursor]]<need) ++cursor;
                if (cursor==fiber_slot_order.size()) throw std::logic_error("no compatible live fiber slot");
                int pick=fiber_slot_order[cursor++];
                unsigned local=0;
                for (unsigned k=0;k<cofactor_ids[pick].size();++k)
                    if ((pat>>cofactor_ids[pick][k])&1) local|=1u<<k;
                result.put(fiber_starts[pick],fiber_widths[pick],local);
            }
            return result;
        }
        Mask result = m & fixed;
        for (auto g : board.groups) {
            if (g.copies == 1) {
                result.put(g.start, g.width, m.slice(g.start, g.width));
                continue;
            }
            std::vector<unsigned> pats;
            pats.reserve(g.copies);
            for (int j = 0; j < g.copies; ++j) {
                auto pat = m.slice(g.start+j*g.width, g.width);
                if (pat) pats.push_back(pat);
            }
            std::sort(pats.begin(), pats.end());
            for (unsigned j = 0; j < pats.size(); ++j)
                result.put(g.start+(g.copies-pats.size()+j)*g.width, g.width, pats[j]);
        }
        return result;
    }
    Mask canonical(Mask m) const {
        auto key = canonical_fibers(m);
        for (const auto& map : board.swaps) {
            Mask translated;
            if (m.has(board.n)) translated.add(board.n);
            for (auto a = m; a;) {
                int i = a.pop();
                if (i < board.n) translated.add(map[i]);
            }
            auto candidate = canonical_fibers(translated);
            if (candidate < key) key = candidate;
        }
        return key;
    }
    Mask reps(Mask m) const {
        if (dynamic_fibers) {
            Mask result=m&fixed;
            std::vector<unsigned> seen;
            for (unsigned j=0;j<fiber_starts.size();++j) {
                unsigned local=m.slice(fiber_starts[j],fiber_widths[j]), global=local_to_global[j][local];
                if (global && std::find(seen.begin(),seen.end(),global)==seen.end()) {
                    seen.push_back(global);
                    result.put(fiber_starts[j],fiber_widths[j],local);
                }
            }
            return result;
        }
        Mask result = m & fixed;
        for (auto g : board.groups) {
            unsigned prev = 0;
            for (int j = 0; j < g.copies; ++j) {
                int i = g.start+j*g.width;
                unsigned pat = m.slice(i, g.width);
                if (pat && pat != prev) result.put(i, g.width, pat);
                prev = pat;
            }
        }
        return result;
    }
    int strip(Mask& m) const {
        int credit = 0;
        std::array<Mask, 64> last{};
        for (Mask work = m; work;) {
            int i = work.pop();
            Mask comp = m & closed[i];
            bool chain = true;
            for (Mask a = comp & ~bit[i]; a;) {
                if ((closed[a.pop()] & m) != comp) { chain = false; break; }
            }
            if (!chain) continue;
            work &= ~comp;
            int w = comp.size();
            if (w >= int(last.size())) throw std::logic_error("chain too long");
            if (last[w]) {
                m &= ~(last[w] | comp);
                last[w] = {};
                credit += w;
            } else last[w] = comp;
        }
        return credit;
    }
    Curve load_curve(int start, int len) const {
        Curve out;
        out.reserve(len);
        for (int i = 0; i < len; ++i) {
            const auto& a = segments[start+i];
            out.push_back({a.begin, {a.b, a.k}});
        }
        return out;
    }
    Thermograph load(CacheRecord e) const {
        return {load_curve(e.left, e.left_n), load_curve(e.right, e.right_n), e.temperature, e.mean};
    }
    void store(Mask m, const Thermograph& val) {
        if (segments.size() >= (u64(1)<<31) || val.left.size() >= 65536 || val.right.size() >= 65536)
            throw std::length_error("curve cache exceeds supported index range; not solved");
        if (val.mean != Stored(val.mean) || val.temperature != Stored(val.temperature))
            throw std::length_error("cached mean exceeds exact storage range");
        CacheRecord e{Stored(val.mean), Stored(val.temperature), std::uint32_t(segments.size()), 0,
                      static_cast<unsigned short>(val.left.size()), static_cast<unsigned short>(val.right.size())};
        auto append = [&](Segment a) {
            if (a.begin != Stored(a.begin) || a.line.b != Stored(a.line.b))
                throw std::length_error("cached segment exceeds exact storage range");
            segments.push_back({Stored(a.begin), Stored(a.line.b), static_cast<signed char>(a.line.k)});
        };
        for (auto a : val.left) append(a);
        e.right = segments.size();
        for (auto a : val.right) append(a);
        table.emplace(m, e);
    }
    Thermograph get(Mask m) {
        ++calls;
        if (!m) return number();
        int credit = strip(m);
        if (!m) return number(credit*UNIT);
        m = canonical(m);
        auto found = table.find(m);
        if (found != table.end()) {
            auto val = load(found->second);
            shift(val, credit*UNIT);
            return val;
        }
        Curve left, right;
        std::array<Mask,128> seen_left,seen_right;
        std::array<bool,128> have_left{},have_right{};
        for (Mask a = reps(m); a;) {
            int i = a.pop();
            if ((up[i] & m) == bit[i]) {
                Mask captured = down[i] & m;
                Mask comparable = captured & ~bit[i];
                unsigned slot=comparable.hash()&127;
                if (!have_left[slot] || seen_left[slot]!=comparable) {
                    have_left[slot]=true;
                    seen_left[slot]=comparable;
                    auto child = get(m & ~captured);
                    tax(child.right, captured.size()*UNIT, -1);
                    merge(left, std::move(child.right), true);
                }
            }
            if ((down[i] & m) == bit[i]) {
                Mask gone = up[i]&m;
                Mask comparable=gone&~bit[i];
                unsigned slot=comparable.hash()&127;
                if (!have_right[slot] || seen_right[slot]!=comparable) {
                    have_right[slot]=true;
                    seen_right[slot]=comparable;
                    auto child = get(m & ~gone);
                    tax(child.left, 0, 1);
                    merge(right, std::move(child.left), false);
                }
            }
        }
        auto value = freeze(std::move(left), std::move(right));
        store(m, value);
        shift(value, credit*UNIT);
        return value;
    }
    std::pair<i128, i128> summarize(Mask m);
    void single_arm(std::int64_t label);
    void rootless_scores();
    i128 rooted_mean(i128& bound, std::int64_t& best) {
        auto z = board.pendant;
        if (board.n == 1) {
            bound = z ? UNIT/2 : 0;
            best = z ? -1 : 1;
            return z ? (z+3)*(UNIT/4) : UNIT/2;
        }
        // Each arm has removed the root. Extra pendants now form independent singleton games.
        i128 largest = 0;
        Curve left;
        auto arm = [&](Mask remaining, int captured, std::int64_t pendants, std::int64_t label) {
            auto [value, child_temp] = summarize(remaining);
            i128 sum = captured*UNIT + value + pendants*(UNIT/2);
            i128 t = std::max(child_temp, pendants ? UNIT/2 : i128(0));
            bound = std::max(bound, t);
            if (sum > largest) { largest = sum; best = label; }
            if (print_progress) std::cerr << "arm " << label << " remaining " << remaining.size()
                << " total " << rational(sum) << " child-bound " << rational(t) << " states "
                << table.size()+summaries.size() << '\n';
        };
        for (Mask a = reps(full); a;) {
            int i = a.pop();
            if (up[i] == bit[i]) arm(full & ~down[i], down[i].size(), z, board.values[i]);
        }
        if (z) {
            arm(full & ~root, 2, z-1, -1);
        }
        if (largest%2) throw std::logic_error("root mean exceeds rational precision");
        if (largest/2 >= bound) return largest/2;
        auto full_arm = [&](Mask remaining, int captured, std::int64_t pendants) {
            auto pairs=pendants/2;
            auto r = get(remaining | ((pendants&1) ? bit[board.n] : Mask{})).right;
            tax(r, (captured+pairs)*UNIT, -1);
            merge(left, std::move(r), true);
        };
        for (Mask a = reps(full); a;) {
            int i = a.pop();
            if (up[i] == bit[i]) full_arm(full & ~down[i], down[i].size(), z);
        }
        if (z) full_arm(full & ~root, 2, z-1);
        auto t = freeze(std::move(left), {{0,{0,1}}});
        if (t.temperature != t.mean) throw std::logic_error("root temperature mismatch");
        best = -2;
        return t.mean;
    }
    void run() {
        i128 bound = 0;
        std::int64_t best = 0;
        i128 mean = rooted_mean(bound, best);
        std::cout << board.n+board.pendant << ',' << board.n << ',' << board.pendant << ',' << board.depth
                  << ',' << rational(mean) << ',' << rational(mean) << ',' << rational(bound) << ','
                  << best << ',' << table.size()+summaries.size() << ',' << calls << ',' << segments.size() << '\n';
    }
    void positions() {
        for (int n; std::cin>>n;) {
            Mask m;
            for (int j=0,i;j<n;++j) {
                if (!(std::cin>>i) || i<0 || i>board.n) throw std::invalid_argument("invalid position index");
                m.add(i);
            }
            auto [value,bound]=summarize(m);
            auto exact=get(m);
            if (value!=exact.mean || bound<exact.temperature) throw std::logic_error("summary disagreement");
            std::cout << rational(value) << ',' << rational(exact.temperature) << ',' << rational(bound) << '\n';
        }
    }
};

#include "summary.hpp"

template<int K> void launch(Board b, std::string mode, std::int64_t arm) {
    Solver<K> solver(std::move(b), mode=="progress");
    if (mode=="positions") solver.positions();
    else if (mode=="arm") solver.single_arm(arm);
    else if (mode=="rootless") solver.rootless_scores();
    else if (mode=="root" || mode=="progress") solver.run();
    else throw std::invalid_argument("unknown solver mode");
}

int main(int argc, char** argv) try {
    auto b = Board::read();
    std::string mode=argc>1 ? argv[1] : "root";
    std::int64_t arm=mode=="arm" && argc>2 ? std::stoll(argv[2]) : 0;
    if (b.n < 64) launch<1>(std::move(b), mode,arm);
    else if (b.n < 128) launch<2>(std::move(b), mode,arm);
    else if (b.n < 256) launch<4>(std::move(b), mode,arm);
    else if (b.n < 512) launch<8>(std::move(b), mode,arm);
    else throw std::invalid_argument("nontrivial core ≥512; not solved");
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 2;
}
