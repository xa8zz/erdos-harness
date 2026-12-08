#pragma once

#include <bit>
#include <cstdint>
#include <utility>

using u64 = std::uint64_t;
using u128 = unsigned __int128;

struct Wide {
    u128 lo = 0, hi = 0;
    constexpr Wide(u128 lo = 0, u128 hi = 0): lo(lo), hi(hi) {}
    explicit operator bool() const { return lo || hi; }
    explicit operator unsigned() const { return unsigned(lo); }
    friend bool operator==(Wide, Wide) = default;
    friend Wide operator|(Wide a, Wide b) { return {a.lo | b.lo, a.hi | b.hi}; }
    friend Wide operator&(Wide a, Wide b) { return {a.lo & b.lo, a.hi & b.hi}; }
    friend Wide operator~(Wide a) { return {~a.lo, ~a.hi}; }
    friend Wide operator<<(Wide a, int n) {
        if (n >= 128) return {0, a.lo << (n - 128)};
        if (!n) return a;
        return {a.lo << n, (a.hi << n) | (a.lo >> (128 - n))};
    }
    friend Wide operator>>(Wide a, int n) {
        if (n >= 128) return {a.hi >> (n - 128), 0};
        if (!n) return a;
        return {(a.lo >> n) | (a.hi << (128 - n)), a.hi >> n};
    }
    friend Wide operator-(Wide a, int n) { return {a.lo - n, a.hi - (a.lo < unsigned(n))}; }
    Wide& operator&=(Wide a) { return *this = *this & a; }
    Wide& operator|=(Wide a) { return *this = *this | a; }
};

inline int count(u128 q) { return std::popcount(u64(q)) + std::popcount(u64(q >> 64)); }
inline int count(Wide q) { return count(q.lo) + count(q.hi); }
inline int first(u128 q) {
    return u64(q) ? std::countr_zero(u64(q)) : 64 + std::countr_zero(u64(q >> 64));
}
inline int first(Wide q) { return q.lo ? first(q.lo) : 128 + first(q.hi); }
inline u64 mix(u64 x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
inline u64 hash_mask(u128 a) { return mix(u64(a) ^ mix(u64(a >> 64))); }
inline u64 hash_mask(Wide a) { return mix(hash_mask(a.lo) ^ (hash_mask(a.hi) + 0x9e3779b97f4a7c15ULL)); }
inline bool before(u128 a, u128 b) { return a < b; }
inline bool before(Wide a, Wide b) { return std::pair(a.hi, a.lo) < std::pair(b.hi, b.lo); }
