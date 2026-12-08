#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using I = int64_t;
using W = __int128_t;
constexpr I Q = 1000000000000LL;

I up(W a, W b) {
    assert(a >= 0 && b > 0);
    return (a + b - 1) / b;
}

I mul(I a, I b) { return up(W(a) * b, Q); }

int main() {
    int D, S, A;
    I scale;
    std::cin >> D >> S >> A >> scale;
    assert(1 <= D && D <= 256 && 10 <= S && S <= 30 && (A == 2 || A == 3));
    int N = S * D, T = N + D;
    std::vector<I> coupon(4096), initial(D), transition(T), poly(T), value(T), last(N);
    for (I &x : coupon) std::cin >> x;
    for (I &x : initial) std::cin >> x;
    for (int j = D; j < T; ++j) {
        I w;
        std::cin >> w;
        I prefix = j / D >= 12 ? Q : coupon[(1u << (j / D)) - 1];
        transition[j] = mul(w, prefix);
    }
    assert(std::cin);
    for (int i = 0; i < T; ++i) {
        I x = i + 1 + D;
        poly[i] = up(W(Q) * x * x * x, W(D) * D * D);
        value[i] = mul(17 * Q, poly[i]);
    }
    auto skipped = [&](int i, int j, int count) {
        I base = I(D) * j;
        I numerator = I(i + 1) * j + I(D + i + 1) *
            (count == 0 ? D : count == 1 ? j + D : j + 2 * D);
        I denom = base * (j + 1);
        I rem = numerator * (j + 1);
        I step = I(std::max(D + i, j + 1)) * base;
        I cap = 1;
        for (int v = 0; rem >= 0; ++v, rem -= step) {
            if (v >= 12) return Q;
            cap = std::max(cap, (1 + rem / denom) * (1 << v));
            if (cap >= 4096) return Q;
        }
        return coupon[cap - 1];
    };
    std::vector<size_t> start(N + 1);
    std::vector<I> intermediate;
    for (int i = 0; i < N; ++i) {
        start[i] = intermediate.size();
        W poly_mass = 0;
        for (int j = D; j < i + D + 1; ++j) {
            I next = mul(transition[j], skipped(i, j, 0));
            last[i] += next;
            I more = mul(mul(next, skipped(i, j, 1)), skipped(i, j, 2));
            intermediate.push_back(more);
            poly_mass += W(more) * poly[j];
        }
        if (i < 10 * D) {
            I s = i + D;
            I lower = I(W(Q) * s * s * s / (W(D) * D * D));
            assert(poly_mass <= W(lower) * 9 * Q / 10);
        }
    }
    start[N] = intermediate.size();
    assert(W(scale) * (2 * 121 + 9 * 11 + 24) < W(9) * Q * (6 * 121) / 10);
    assert(10 * scale <= 17 * Q);
    std::vector<I> next = value;
    for (int iteration = 0; iteration < 160; ++iteration) {
        for (int i = 0; i < N; ++i) {
            W acc = 0;
            size_t at = start[i];
            for (int j = D; j < i + D + 1; ++j) acc += W(intermediate[at++]) * value[j];
            next[i] = std::min(value[i], last[i] + up(acc, Q));
        }
        value.swap(next);
    }
    W mass = 0;
    for (int i = 0; i < D; ++i) mass += W(initial[i]) * (Q + value[i]);
    I result = up(mass, Q);
    std::cout << A << " full-rank upper " << result << "/" << Q << '\n';
    assert(result < 2 * Q);
}
