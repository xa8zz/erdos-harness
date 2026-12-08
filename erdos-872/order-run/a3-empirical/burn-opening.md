# Why burn-squared opens with smooth, highly divisible numbers

**Strategy-specific exact statement, not a bound on `L`.** At the empty board write `u_d=floor(n/d)-1`. The score of an upper-half move `x` is

\[
 B_n(x)=\sum_{\substack{d\mid x\\d>1}}u_d^2.
\]

The term at `d=x` is zero. Uniformly in upper-half `x`,
\[
 0\le \sigma_{-2}(x)-1-B_n(x)/n^2
 \le \frac4n\sum_{d\mid x}\frac1d\le\frac{4(1+\log n)}n .
\]
Indeed `0 ≤ n/d−u_d < 2`. The maximum normalized score tends to `ζ(2)−1`: for each fixed `K`, take a multiple of `lcm(1,…,K)` in the upper half, which exists for all sufficiently large `n`, and then let `K` grow. Consequently, **every maximizing-opening sequence is eventually divisible by every fixed integer `m`**. Omitting `m>1` loses a fixed `1/m²` from the limiting supremum.

There also exists, at *every finite* `n`, a maximizing upper-half `x` whose prime exponents decrease weakly on consecutive primes starting at 2. Extend the displayed sum, inclusive of `d=x`, to all `x≤n`. Multiplying by a power of two to reach the upper half cannot lower it. Choose the smallest maximizer of the extended problem. If primes `p<q` have exponents `a<b`, replace `x` by `xp/q`, which is smaller. For each divisor lost of the form `t p^i q^b` (`0≤i≤a`, `(t,pq)=1`), assign the distinct new divisor `t p^(a+1) q^(b-a-1+i)`. It is smaller by the factor `(p/q)^(a+1-i)` and hence has at least as much weight. Other new divisors have nonnegative weight. This contradicts minimality, so there are no inversions. Padding by powers of 2 preserves this property.

This arithmetic explains the simulated openings but not their minimax optimality. At `n=10⁴,10⁵,10⁶`, the implementation chooses `5040=2⁴·3²·5·7`, `55440=2⁴·3²·5·7·11`, and `720720=2⁴·3²·5·7·11·13`. They remove 58, 118, 238 proper divisors; just 4, 5, 6 respectively are primes. In contrast, the true minimax at `n=65` has unique optimal opening `30`, outside the upper half.

`python opening_math.py` checks the uniform inequality and existence of a maximizing exponent-sorted integer independently at every `n=2..500`.
