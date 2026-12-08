#pragma once

#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <map>
#include <stdexcept>
#include <unordered_map>
#include <vector>

using U = std::uint64_t;
#ifndef WORDS
#define WORDS 4
#endif
static_assert(1<=WORDS && WORDS<=32);
constexpr int Size = 64 * WORDS;

struct Mask {
    std::array<U, WORDS> w{};
    bool operator==(const Mask&) const = default;
    explicit operator bool() const { for (U x : w) if (x) return true; return false; }
    Mask operator&(const Mask& b) const {
        Mask r;
        for (int i=0; i<WORDS; ++i) r.w[i]=w[i]&b.w[i];
        return r;
    }
    void operator|=(const Mask& b) {
        for (int i=0; i<WORDS; ++i) w[i]|=b.w[i];
    }
    void remove(const Mask& b) {
        for (int i=0; i<WORDS; ++i) w[i]&=~b.w[i];
    }
    bool test(int i) const { return (w[i/64]>>(i%64))&1; }
    void toggle(int i) { w[i/64]^=U{1}<<(i%64); }
    void set(int i) { w[i/64]|=U{1}<<(i%64); }
    void clear(int i) { w[i/64]&=~(U{1}<<(i%64)); }
    int pop() {
        for (int i=0; i<WORDS; ++i) if (w[i]) {
            int j=std::countr_zero(w[i]);
            w[i]&=w[i]-1;
            return 64*i+j;
        }
        return -1;
    }
    int last() const {
        for (int i=WORDS-1; i>=0; --i) if (w[i])
            return 64*i+63-std::countl_zero(w[i]);
        return -1;
    }
    int count() const {
        int s=0;
        for (U x : w) s+=std::popcount(x);
        return s;
    }
    U extract(int j, U low) const {
        assert(0<=j && j<Size);
        U r=w[j/64]>>(j%64);
        if (j%64 && j/64+1<WORDS) r|=w[j/64+1]<<(64-j%64);
        return r&low;
    }
    void insert(int j, U v) {
        assert(0<=j && j<Size);
        w[j/64]|=v<<(j%64);
        if (j%64 && j/64+1<WORDS) w[j/64+1]|=v>>(64-j%64);
    }
};

struct Geometry {
    int n, b, isolates=0, first_isolate=0, least=0, primorial=0, max_rank=0, core_primes=0;
    std::vector<int> core, core_atoms;
    std::map<int,std::vector<int>> fibers;
    int active=0, faces2=0, faces3=0, faces4p=0, max_fiber=0;
    U pairs3=0;

    Geometry(int n, int b) : n(n), b(b) {
        if (n<2) throw std::invalid_argument("N must be at least 2");
        std::vector<int> spf(n+1);
        int second=0;
        for (int p=2; p<=n; ++p) if (!spf[p]) {
            for (std::int64_t x=p; x<=n; x+=p) if (!spf[x]) spf[x]=p;
            if (p<=b) continue;
            if (!least) least=p;
            else if (!second) second=p;
            if (!primorial) primorial=p;
            else if (std::int64_t(primorial)*p<=n) primorial*=p;
        }
        std::unordered_map<int,int> triples_per_pair;
        for (int x=2; x<=n; ++x) {
            if (spf[x]<=b) continue;
            int quotient=x, last=0, rank=0;
            std::array<int,3> first{};
            while (quotient>1) {
                int p=spf[quotient];
                if (p<=last) break;
                if (rank<3) first[rank]=p;
                quotient/=p; last=p; ++rank;
            }
            if (quotient!=1) continue;
            max_rank=std::max(max_rank,rank);
            faces2+=rank==2;
            faces3+=rank==3;
            faces4p+=rank>=4;
            if (rank==3) for (auto p : first) pairs3+=triples_per_pair[x/p]++;
            int partner=x==least?second:least;
            if (rank==1 && (!partner || std::int64_t(x)*partner>n)) {
                if (!isolates) first_isolate=x;
                ++isolates;
                continue;
            }
            if (std::int64_t(last)*last<=n) {
                core.push_back(x);
                if (rank==1) { core_atoms.push_back(x); ++core_primes; }
            } else {
                auto& f=fibers[last]; f.push_back(x);
                max_fiber=std::max(max_fiber,int(f.size()));
            }
            ++active;
        }
    }
};
