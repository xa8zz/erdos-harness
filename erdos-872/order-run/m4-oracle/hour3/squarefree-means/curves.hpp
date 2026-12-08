#pragma once
#include "fixed.hpp"
#include <algorithm>
#include <limits>
#include <vector>

struct Line {
    i128 b = 0;
    int k = 0;
    i128 at(i128 x) const { return b + k*x; }
    bool operator==(const Line&) const = default;
};

struct Segment {
    i128 begin;
    Line line;
};
using Curve = std::vector<Segment>;
struct Thermograph {
    Curve left, right;
    i128 temperature = 0, mean = 0;
};

inline Thermograph number(i128 value = 0) {
    return {{{0, {value, 0}}}, {{0, {value, 0}}}, 0, value};
}
inline Line line_at(const Curve& c, i128 x) {
    for (auto it = c.rbegin(); it != c.rend(); ++it) if (it->begin <= x) return it->line;
    throw std::logic_error("missing initial segment");
}
inline void emit(Curve& c, i128 x, Line a) {
    if (!c.empty() && c.back().begin == x) c.pop_back();
    if (c.empty() || !(c.back().line == a)) c.push_back({x, a});
}
inline void shift(Thermograph& t, i128 credit) {
    if (!credit) return;
    for (auto& l : t.left) l.line.b += credit;
    for (auto& r : t.right) r.line.b += credit;
    t.mean += credit;
}
inline void tax(Curve& c, i128 amount, int slope) {
    for (auto& s : c) { s.line.b += amount; s.line.k += slope; }
}
inline i128 intersection(Line x, Line y) {
    int d = x.k-y.k;
    i128 n = y.b-x.b;
    if (!d || n%d) throw std::logic_error("nonrepresentable intersection");
    return n/d;
}

inline constexpr i128 INFTY = i128(1) << 110;

inline Line best_at(Line a, Line b, i128 x, bool max) {
    if (a.at(x) != b.at(x)) {
        return (a.at(x) > b.at(x)) == max ? a : b;
    }
    return (a.k > b.k) == max ? a : b;
}

inline Curve envelope_merge(const Curve& a, const Curve& b, bool maximum) {
    Curve result;
    std::size_t i = 0, j = 0;
    i128 t = 0;
    for (;;) {
        const auto x = a[i].line, y = b[j].line;
        i128 end = std::min(i+1 < a.size() ? a[i+1].begin : INFTY,
                            j+1 < b.size() ? b[j+1].begin : INFTY);
        emit(result, t, best_at(x, y, t, maximum));
        if (x.k != y.k) {
            i128 cross = intersection(x, y);
            if (cross > t && cross < end)
                emit(result, cross, best_at(x, y, cross, maximum));
        }
        if (end == INFTY) break;
        if (i+1 < a.size() && a[i+1].begin == end) ++i;
        if (j+1 < b.size() && b[j+1].begin == end) ++j;
        t = end;
    }
    return result;
}
inline void merge(Curve& out, Curve other, bool maximum) {
    if (out.empty()) out = std::move(other);
    else out = envelope_merge(out, other, maximum);
}

inline Thermograph freeze(Curve left, Curve right) {
    std::size_t i = 0, j = 0;
    i128 t = 0;
    for (;;) {
        Line x = left[i].line, y = right[j].line;
        i128 next = std::min(i+1 < left.size() ? left[i+1].begin : INFTY,
                             j+1 < right.size() ? right[j+1].begin : INFTY);
        if (x.at(t) < y.at(t)) throw std::logic_error("crossed scaffolds");
        i128 meet = x.at(t) == y.at(t) ? t : x.k == y.k ? INFTY : intersection(x,y);
        if (meet >= t && meet <= next && meet != INFTY) {
            i128 value = x.at(meet);
            while (!left.empty() && left.back().begin >= meet) left.pop_back();
            while (!right.empty() && right.back().begin >= meet) right.pop_back();
            emit(left, meet, {value, 0});
            emit(right, meet, {value, 0});
            return {std::move(left), std::move(right), meet, value};
        }
        if (next == INFTY) throw std::logic_error("no meeting");
        if (i+1 < left.size() && left[i+1].begin == next) ++i;
        if (j+1 < right.size() && right[j+1].begin == next) ++j;
        t = next;
    }
}
