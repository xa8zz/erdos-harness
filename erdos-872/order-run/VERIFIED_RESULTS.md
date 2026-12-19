# Erdős Problem #872: December 2026 verified results

In the divisibility game on $\{2,\ldots,n\}$, each move adds an integer incomparable under divisibility with all previous selections. Prolonger maximizes the total number of moves; Shortener minimizes it. Write $L_P=L$ and $L_S$ for the two minimax lengths, with Prolonger and Shortener starting, respectively. For large $n$, let

$$
\alpha_i(n)=\frac{\log(n/L_i(n))}{\log\log n},\qquad i\in\{P,S\}.
$$

The bounds below do not determine the exact order of $L_i(n)$ or prove that $\alpha_i(n)$ converges.

## Tier A — End-to-End Lean Proofs

[PALOMAR-2026-12-19-000072 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000072&version=1) registers eleven theorems from the standalone port at [`xa8zz/erdos-872-order-lean@81a7c747`](https://github.com/xa8zz/erdos-872-order-lean/tree/81a7c747c77d23c5fe6444d221736664a7d66bc7), checked by Lean 4.37.0, Con-Ron, and NanoDa. The original Lean 4.33.1 proofs are linked below. The entry does not cover the Tier B exponent bounds.

The proofs use `Erdos872.L` from the [`FormalConjectures.ErdosProblems.«872»` module](https://github.com/google-deepmind/formal-conjectures/blob/91804c04e56b45f7b1a8c398737b9df77a3118d8/FormalConjectures/ErdosProblems/872.lean#L1-L152) verbatim. `OrderAudit.shortFirst` uses the same position, fuel, and evaluation function and changes only the initial mover. The listed theorem closures have zero `sorry` and depend only on `[propext, Classical.choice, Quot.sound]`: no problem-specific axioms or numerical certificate inputs.

**Upper bound.** [`Erdos872.both_log_bound`](audit-63/lean/Power/Upper.lean#L33-L55) proves that a single constant $C$ bounds both lengths by $Cn/(1+\log n)^{1/5000}$ for every $n$. `Erdos872.both_log_power` proves that both lengths are at most $n/(\log n)^{1/10000}$ eventually; `Erdos872.L_log_power` states the Prolonger-first specialization. See the [proof map and build commands](audit-63/lean/README.md).

**Lower bound.** [`OrderAudit.growing_rank_lower` and `OrderAudit.short_growing_rank_lower`](audit-63/Lower.lean) prove that, for both starts and all sufficiently large $n$, with $H=\log\log n$,

$$
L_i(n)\ge \frac{n}{\log n}\exp\!\left(\log H\left[\frac{\log\log H}{\log 2}-D_i\right]\right),
\qquad (D_P,D_S)=(10,12).
$$

The gain over $n/\log n$ beats every fixed power of $\log\log n$ but is not a fixed power of $\log n$. The finite guarantees `OrderAudit.upper_half_real` and `OrderAudit.shortFirst_sum` hold for $n\ge2$; the Shortener-first proof does not assume any particular opener. See the [theorem statements, pins, and kernel checks](audit-63/LOWER_AUDIT.md#5-lean-4-exact-scope-proof-and-reproduction).

## Tier B — Independently Audited Computer-Assisted Proofs

These are mathematical proofs with reproducible directed certificates, not end-to-end Lean proofs of the decimal exponents. The [upper](audit-63/UPPER_AUDIT.md) and [lower](audit-63/LOWER_AUDIT.md) audits check the analytic estimates and transfers to actual integer boards. The [certificate audit](audit-63/EXACT_AND_CERTS_AUDIT.md#numerical-certificates) documents zero-cache, byte-for-byte regeneration of the 7,077,888-cell and 19,267,584-cell ideal-pressure charts and exact rational sign comparisons. The [41 A4 checks](a4-verify/lean/Check.lean) and [19 M1 finite checks](audit-63/LOWER_AUDIT.md#commands-and-checks) cover 60 finite algebraic and combinatorial theorems. Additional [Wave 2 arithmetic checks](audit-63/certificates/Arithmetic.lean) verify rational inequalities, not the input integrals or strategy transfers.

**Wave 1.** For both starters, the [seven upper-bound rungs](audit-63/UPPER_AUDIT.md#verdict) culminate in $L_i(n)\ll n/(\log n)^{0.551}$, and the [tagged-batch lower bound](audit-63/TAGGED_POWER.md) gives $L_i(n)\gg n/(\log n)^{17/20}$. Thus the limiting lower and upper saving exponents lie in $[0.551,0.85]$.

**Repaired Wave 2.** The [terminal-padding repair](audit-63/WAVE2_REPAIR.md#4-terminal-padding-the-missing-comparison) extends the finite-to-infinite comparison from smooth prices to the mixed offers used by the certificate. The repaired comparison and exact whole-word interpolation give $L_i(n)\ll n/(\log n)^{20553/34250}$, where $20553/34250=0.6000875912408759\ldots$. The [starter comparison](audit-63/STARTERS.md) proves $L_P(n)/L_S(n)=(\log n)^{o(1)}$, so the two starts share a liminf and share a limsup. Together with the [strict-separation proof](audit-63/LOWER_AUDIT.md#4-why-the-strict-conclusion-needs-more), this yields, for both starters and a single fixed, unevaluated $d'>0$,

$$
0.60008759124 < \frac{20553}{34250}
\le \liminf_{n\to\infty}\alpha_i(n)
\le \limsup_{n\to\infty}\alpha_i(n)
\le c_{\mathrm{clone,full}}-d'.
$$

Here $c_{\mathrm{clone,full}}$ is the crossing of two for the unrestricted ideal clone pressure, in the before-half convention. Its [separate directed enclosure](audit-63/EXACT_AND_CERTS_AUDIT.md#unrestricted-ideal-clone-pressure) is

$$
0.60108794 < c_{\mathrm{clone,full}}
\le \frac{96252449402301881}{159968636582790500}
< 0.601695753983 < 0.601696 .
$$

The ideal lower endpoint is **not** a lower bound on the actual-game saving exponent. For actual lengths, the positive pressure certificate and integer-board transfer give $L_i(n)>n/(\log n)^{0.601696}$ eventually, independently of the unevaluated strict gap.

**Precision corrections to the [sprint report](FINAL_REPORT.md).**

- [Line 40](FINAL_REPORT.md#L40): opening $2$ is optimal in the unit-weight endpoint game and incurs no logarithmic-exponent loss for official length. Exact optimality of that opener in the original finite game was not proved.
- Endpoint restriction does not preserve raw minimax length. On the original board at $n=65$, Prolonger can obtain $26$ only by opening $30$; the best upper-half opener gives $24$. The endpoint reduction concerns the colored score, not raw length. See the [counterchecks](audit-63/STARTERS.md#5-what-can-transfer-about-the-opener-exact-order-guardrails).
- [Lines 31–32](FINAL_REPORT.md#L31-L32): the 7,077,888-cell regeneration is for the negative ideal-pressure sign; its completed byte comparison was recorded at `d3fb409`, not the initial report `399772f`. The positive sign uses a separate construction. The exact rational ceilings, rather than the displayed rounded decimal equalities, are authoritative.

## Exact Minimax Sequences ($n=1,\ldots,200$)

Download [Prolonger first, $L(n)$](audit-63/L.txt), [Shortener first, $S(n)$](audit-63/S.txt), or the [CSV with search counts](audit-63/verified.csv). Two independently implemented C++ solvers, [threshold minimax](a3-empirical/exact.cpp) and [signed alpha-beta](audit-63/verify.cpp), agree on every nonempty board through $200$. Both check complete cache keys, so hash collisions cannot change a value. At $n=1$ the board is empty and both values are $0$; at $n=200$ the pair is $(69,57)$. The data agree with all 160 previously published terms and were [posted in `teorth/erdosproblems#708`](https://github.com/teorth/erdosproblems/issues/708#issuecomment-7733739289). These are exact finite values, not evidence used to prove the asymptotic bounds.

## Audit record and AI disclosure

| Artifact | Source commit |
|---|---|
| [December sprint report](FINAL_REPORT.md) | `cf8a8df` |
| [Upper-bound audit](audit-63/UPPER_AUDIT.md) and [Wave 2 repair](audit-63/WAVE2_REPAIR.md) | `517ade9` |
| [Lower-bound and strict-separation audit](audit-63/LOWER_AUDIT.md) | `d935bf5` |
| [Exact minimax and certificate audit](audit-63/EXACT_AND_CERTS_AUDIT.md) | `a7659af` |

Om Buddhdev directed the work with GPT-6.2 Astra, GPT-6.3 Astra, and GPT-6.2 Sol. Verification included independent Lean kernel checks and independent solver and certificate replays from empty caches. The proof and replay records above describe the scope of those checks; they do not imply community peer review.
