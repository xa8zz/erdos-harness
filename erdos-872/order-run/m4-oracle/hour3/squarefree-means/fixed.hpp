#pragma once
#include <array>
#include <bit>
#include <cstdint>
#include <ostream>
#include <stdexcept>
#include <string>
#include <type_traits>

using u64 = std::uint64_t;
using i128 = __int128;
using u128 = unsigned __int128;

#ifndef THERM_BITS
#define THERM_BITS 48
#endif

inline constexpr i128 UNIT = i128(1) << THERM_BITS;
using Stored = std::conditional_t<(THERM_BITS<=21), std::int32_t, std::int64_t>;

inline std::string decimal(u128 x) {
    if (!x) return "0";
    std::string out;
    while (x) {
        out.insert(out.begin(), '0' + x%10);
        x /= 10;
    }
    return out;
}

inline std::string rational(i128 v) {
    bool neg = v < 0;
    u128 x = neg ? -v : v, d = UNIT;
    while (d > 1 && !(x & 1)) { d >>= 1; x >>= 1; }
    return (neg ? "-" : "") + decimal(x) + (d == 1 ? "" : "/" + decimal(d));
}

inline u64 mix(u64 x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

template<int K> struct Bits {
    std::array<u64, K> words{};
    explicit operator bool() const {
        for (auto word : words) if (word) return true;
        return false;
    }
    void add(int i) { words[i/64] |= u64(1) << (i%64); }
    bool has(int i) const { return (words[i/64] >> (i%64)) & 1; }
    int size() const {
        int n = 0;
        for (auto word : words) n += std::popcount(word);
        return n;
    }
    int first() const {
        for (int i = 0; i < K; ++i) if (words[i]) return 64*i + std::countr_zero(words[i]);
        throw std::logic_error("empty mask");
    }
    int pop() {
        for (int i = 0; i < K; ++i) if (words[i]) {
            int x = 64*i + std::countr_zero(words[i]);
            words[i] &= words[i]-1;
            return x;
        }
        throw std::logic_error("empty mask");
    }
    u64 hash() const {
        u64 h = 0;
        for (auto word : words) h = mix(h ^ word);
        return h;
    }
    unsigned slice(int i, int n) const {
        int j = i/64, k = i%64;
        u64 a = words[j] >> k;
        if (k + n > 64) a |= words[j+1] << (64-k);
        return unsigned(a) & ((1u << n)-1);
    }
    void put(int i, int n, unsigned a) {
        int w = i/64, k = i%64;
        words[w] |= u64(a) << k;
        if (k+n > 64) words[w+1] |= u64(a) >> (64-k);
    }
    Bits& operator|=(Bits other) {
        for (int i = 0; i < K; ++i) words[i] |= other.words[i];
        return *this;
    }
    Bits& operator&=(Bits other) {
        for (int i = 0; i < K; ++i) words[i] &= other.words[i];
        return *this;
    }
    friend Bits operator|(Bits a, Bits b) { return a |= b; }
    friend Bits operator&(Bits a, Bits b) { return a &= b; }
    friend Bits operator~(Bits a) {
        for (auto& word : a.words) word = ~word;
        return a;
    }
    bool operator==(const Bits&) const = default;
    bool operator<(const Bits& other) const {
        for (int i = K-1; i >= 0; --i) {
            if (words[i] != other.words[i]) return words[i] < other.words[i];
        }
        return false;
    }
};
