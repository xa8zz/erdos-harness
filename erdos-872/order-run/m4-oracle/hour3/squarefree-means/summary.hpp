#pragma once

template<int K>
std::pair<i128,i128> Solver<K>::summarize(Mask m) {
    ++calls;
    if (!m) return {0,0};
    i128 credit=strip(m)*UNIT;
    if (!m) return {credit,0};
    m=canonical(m);
    if (auto entry=summaries.find(m))
        return {credit+entry->first,entry->second};
    if (auto it=table.find(m); it!=table.end())
        return {credit+it->second.mean,it->second.temperature};

    i128 mean=0,bound=0;
    std::vector<Mask> parts;
    if (components(m,parts)) {
        for (auto part:parts) {
            auto [v,t]=summarize(part);
            mean+=v; bound=std::max(bound,t);
        }
    } else {
        i128 l=-INFTY,r=INFTY,lt=INFTY,rt=INFTY;
        std::array<Mask,64> seen_left,seen_right;
        std::array<bool,64> have_left{},have_right{};
        for (auto a=reps(m);a;) {
            int i=a.pop();
            if ((up[i]&m)==bit[i]) {
                Mask gone=down[i]&m, other=gone&~bit[i];
                unsigned slot=other.hash()&63;
                if (!have_left[slot] || !(seen_left[slot]==other)) {
                    have_left[slot]=true;seen_left[slot]=other;
                    auto [v,t]=summarize(m&~gone);
                    v+=gone.size()*UNIT;
                    if (v>l) {l=v;lt=t;} else if (v==l) lt=std::min(lt,t);
                }
            }
            if ((down[i]&m)==bit[i]) {
                Mask gone=up[i]&m,other=gone&~bit[i];
                unsigned slot=other.hash()&63;
                if (!have_right[slot] || !(seen_right[slot]==other)) {
                    have_right[slot]=true;seen_right[slot]=other;
                    auto [v,t]=summarize(m&~gone);
                    if (v<r) {r=v;rt=t;} else if (v==r) rt=std::min(rt,t);
                }
            }
        }
        if (l>=r && l!= -INFTY && r!=INFTY && (l-r)%2==0 && (l-r)/2>=std::max(lt,rt)) {
            mean=(l+r)/2;
            bound=(l-r)/2;
        } else {
            auto g=get(m);
            return {credit+g.mean,g.temperature};
        }
    }
    if (mean!=Stored(mean) || bound!=Stored(bound)) throw std::length_error("summary exceeds exact storage range");
    summaries.insert(m,std::pair(Stored(mean),Stored(bound)));
    return {credit+mean,bound};
}

template<int K>
void Solver<K>::single_arm(std::int64_t label) {
    Mask remaining;
    std::int64_t pendants=board.pendant;
    int captured;
    if (label==-1) {
        if (!pendants) throw std::invalid_argument("no pendant arm");
        remaining=full&~root;
        --pendants;
        captured=2;
    } else {
        auto it=std::find(board.values.begin(),board.values.end(),label);
        if (it==board.values.end()) throw std::invalid_argument("unknown arm product");
        int i=it-board.values.begin();
        if (up[i]!=bit[i] || (label==1 && pendants)) throw std::invalid_argument("arm is not maximal");
        remaining=full&~down[i];
        captured=down[i].size();
    }
    auto [value,child_bound]=summarize(remaining);
    auto bound=std::max(child_bound,pendants ? UNIT/2 : i128(0));
    i128 intercept=captured*UNIT+value+pendants*(UNIT/2);
    if (intercept%2) throw std::logic_error("arm crossing not representable");
    i128 lower=intercept/2;
    if (lower<bound) {
        auto right=get(remaining|((pendants&1) ? bit[board.n] : Mask{})).right;
        tax(right,(captured+pendants/2)*UNIT,-1);
        auto t=freeze(std::move(right),{{0,{0,1}}});
        lower=t.mean;
    }
    std::cout << label << ',' << captured << ',' << rational(value) << ',' << pendants << ','
              << rational(bound) << ',' << rational(lower) << ',' << table.size()+summaries.size() << '\n';
}

template<int K>
void Solver<K>::rootless_scores() {
    auto live=full&~root;
    auto z=board.pendant;
    auto core=summarize(live);
    auto game=get(live|((z&1) ? bit[board.n] : Mask{}));
    shift(game,(z/2)*UNIT);
    i128 mean=core.first+z*(UNIT/2);
    if (game.mean!=mean) throw std::logic_error("rootless additive mean disagreement");
    std::cout << board.n+z-1 << ',' << rational(game.left[0].line.b) << ','
              << rational(game.right[0].line.b) << ',' << rational(game.mean) << ','
              << rational(game.temperature) << ',' << table.size()+summaries.size() << '\n';
}
